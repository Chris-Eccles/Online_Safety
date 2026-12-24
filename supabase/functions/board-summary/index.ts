// board-summary: when the teacher ends a class board, emails them the lesson's results before every answer and name is
// deleted: each question's results (both rounds if the class voted again), the misconceptions with the names behind
// them, who was confidently wrong, typed and long answers, and the prep count. The email is the only record kept.
// It also lists each student's engagement and success, and attaches a JSON file (kind "board") for the offline dashboard.
// The browser sends the board's teacher key (only the teacher laptop has it). Secrets: RESEND_API_KEY.
// Deploy with verify_jwt off.
import { createClient } from "npm:@supabase/supabase-js@2";

const ORIGINS = [/^https:\/\/(www\.)?abity\.co\.uk$/, /^https:\/\/abity-home-[a-z0-9-]+-chris-eccles-projects\.vercel\.app$/];
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
function cors(req: Request): Record<string, string> {
  const o = req.headers.get("Origin") || "";
  return { "Access-Control-Allow-Origin": ORIGINS.some(r => r.test(o)) ? o : "https://abity.co.uk",
    "Access-Control-Allow-Headers": "apikey, content-type, authorization, x-client-info", "Access-Control-Allow-Methods": "POST, OPTIONS", "Vary": "Origin" };
}
const reply = (req: Request, body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { ...cors(req), "Content-Type": "application/json" } });
const esc = (s: unknown) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]!));
const classOf = (year: number, group: string) => /^[A-Z][12]$/.test(group) && year >= 12 ? `${year}${group[0]} P${group[1]}` : `${year}${group}`;
const SHAPES = ["■", "●", "▲", "✖"], TF = ["True", "False"], CONF = ["sure", "not sure", "guessing"];

// The same matching rules as the board (abity.board_norm and abity.board_match)
const norm = (t: unknown) => String(t ?? "").trim().replace(/\s+/g, " ").toLowerCase().replace(/\s*[.!?]+$/, "");
const wrongs = (w: any): string[] => Array.isArray(w.answers) ? w.answers : w.answer ? [w.answer] : [];
function match(sc: any, marks: string[], t: string) {
  const n = norm(t);
  if ((sc.accept || []).some((a: string) => norm(a) === n) || marks.includes(n)) return { kind: "ok", w: null as any };
  for (const w of sc.wrong || []) if (wrongs(w).some(a => a && norm(a) === n)) return { kind: "wrong", w };
  return { kind: "other", w: null as any };
}
const who = (a: any) => a.name || `Student ${a.n}`;

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(req) });
  if (req.method !== "POST") return reply(req, { error: "Use POST." }, 405);
  let b: any;
  try { b = JSON.parse((await req.text()).slice(0, 2000)); } catch { return reply(req, { error: "Bad request." }, 400); }
  const key = String(b.key || "");
  if (!/^[0-9a-f]{40,}$/.test(key)) return reply(req, { error: "Bad request." }, 400);
  const { data: S, error } = await db.rpc("site_board_summary", { p_key: key });
  if (error || !S || !S.ok) return reply(req, { error: "This board has ended." }, 404);
  // An empty board still gets its summary email, saying there were no answers (24 Dec 2026)

  // Group answers by question number: slide, round 2 (1000 + slide), check question (10000 + slide * 100 + route)
  const byKey = new Map<number, any[]>();
  for (const a of S.answers) { if (!byKey.has(a.k)) byKey.set(a.k, []); byKey.get(a.k)!.push(a); }
  // Each student's latest answer per slide counts for follow-up: a round 2 answer replaces their round 1 answer
  const latest = new Map<string, { mis: string; sure: boolean; slide: number }>();   // "slide|stage|name" -> what it showed
  const blocks: string[] = [];
  const slideOf = (k: number) => k >= 10000 ? Math.floor((k - 10000) / 100) : k >= 1000 ? k - 1000 : k;
  const stageOf = (k: number) => k >= 10000 ? 2 : k >= 1000 ? 1 : 0;
  for (const k of [...byKey.keys()].sort((x, y) => slideOf(x) - slideOf(y) || stageOf(x) - stageOf(y) || x - y)) {
    const ans = byKey.get(k)!;
    let slide: number, label: string, sc: any;
    if (k >= 10000) { slide = Math.floor((k - 10000) / 100); const r = (k - 10000) % 100; const route = S.scenes[slide]?.routes?.[r];
      sc = { title: "Check question", ...(route?.check || {}) }; label = `Slide ${slide + 1} · check question after "${route?.label || "route"}"`; }
    else if (k >= 1000) { slide = k - 1000; sc = S.scenes[slide]; label = `Slide ${slide + 1} · round 2 (after discussion)`; }
    else { slide = k; sc = S.scenes[slide]; label = `Slide ${slide + 1}${byKey.has(1000 + k) ? " · round 1" : ""}`; }
    if (!sc) continue;
    const marks: string[] = (S.marks || {})[String(k)] || [];
    const total = ans.length; let right = 0; const rows: string[] = [];
    const slot = (a: any) => `${slide}|${k >= 10000 ? "c" + k : "q"}|${who(a)}`;
    const note = (mis: string, a: any) => { const x = latest.get(slot(a))!; x.mis = mis || ""; };
    const sure = (a: any, ok: boolean) => { latest.set(slot(a), { mis: "", sure: !ok && a.conf === 0, slide }); };
    if (sc.mode === "shapes" || sc.mode === "tf") {
      const opts = sc.mode === "tf" ? TF : SHAPES;
      opts.forEach((g, i) => {
        const ps = ans.filter(a => a.choice === i), ok = sc.correct != null && Number(sc.correct) === i, mis = (sc.misconceptions || [])[i];
        if (ok) right += ps.length;
        ps.forEach(a => { sure(a, ok); if (!ok && mis) note(mis, a); });
        if (!ps.length && !ok) return;
        rows.push(`<tr><td>${esc(g)} ${esc((sc.options || [])[i] || "")}${ok ? " <b style='color:#15803d'>✓</b>" : ""}</td><td style="text-align:right">${ps.length}</td>` +
          `<td>${ok ? "" : esc(mis || "")}${!ok && ps.length ? `<br><span style="color:#475569">${ps.map(a => esc(who(a))).join(", ")}</span>` : ""}</td></tr>`);
      });
    } else if (sc.mode === "type") {
      const groups = new Map<string, { label: string; mis: string; ok: boolean; ps: any[] }>();
      for (const a of ans) {
        const m = sc.long ? { kind: "other", w: null } : match(sc, marks, a.text || "");
        const gk = m.kind === "other" ? "o:" + norm(a.text) : m.kind + ":" + (m.w ? wrongs(m.w)[0] : "");
        if (!groups.has(gk)) groups.set(gk, { label: m.kind === "ok" ? "Correct" : m.kind === "wrong" ? `'${wrongs(m.w)[0]}'` : `'${a.text}'`, mis: m.w?.misconception || "", ok: m.kind === "ok", ps: [] });
        groups.get(gk)!.ps.push(a); sure(a, m.kind === "ok"); if (m.kind === "ok") right++; if (m.w?.misconception) note(m.w.misconception, a);
      }
      if (sc.long) rows.push(...ans.map(a => `<tr><td colspan="3"><b>${esc(who(a))}</b>: ${esc(a.text)}</td></tr>`));
      else for (const g of [...groups.values()].sort((x, y) => Number(y.ok) - Number(x.ok) || y.ps.length - x.ps.length))
        rows.push(`<tr><td>${esc(g.label)}${g.ok ? " <b style='color:#15803d'>✓</b>" : ""}</td><td style="text-align:right">${g.ps.length}</td>` +
          `<td>${esc(g.mis)}${g.ok ? "" : `<br><span style="color:#475569">${g.ps.map(a => esc(who(a))).join(", ")}</span>`}</td></tr>`);
    } else continue;
    const pct = total ? Math.round(100 * right / total) : 0;
    blocks.push(`<h4 style="margin:18px 0 4px;color:#1E3A5F">${esc(label)}: ${esc(sc.title || "")}</h4>
      <p style="margin:0 0 6px">${esc(sc.prompt || "")}<br><b>${total} answers${sc.long ? "" : ` · ${pct}% correct`}</b></p>
      <table style="border-collapse:collapse;width:100%;font-size:14px" cellpadding="4">${rows.join("")}</table>`);
  }
  const follow = new Map<string, Set<string>>(), confWrong = new Map<string, string[]>();
  for (const [key, x] of latest) {
    const name = key.split("|").slice(2).join("|");
    if (x.mis) { if (!follow.has(x.mis)) follow.set(x.mis, new Set()); follow.get(x.mis)!.add(name); }
    if (x.sure) { const l = confWrong.get(name) || []; l.push(`slide ${x.slide + 1}`); confWrong.set(name, l); }
  }
  // ---- Each student's engagement and success. Their final answer per slide counts (round 2 if they voted again).
  // Success is judged only where the slide has a right answer; long written answers are not marked.
  const JUDGED = ["shapes", "tf", "type"];
  const Q = S.scenes.filter((s: any) => s && JUDGED.includes(s.mode)).length;
  const marksFor = (k: number) => (S.marks || {})[String(k)] || [];
  type J = { ok: boolean | null; mis: string | null };
  const judge = (sc: any, marks: string[], a: any): J => {
    if (!sc) return { ok: null, mis: null };
    if (sc.mode === "shapes" || sc.mode === "tf") {
      if (a.choice == null || sc.correct == null) return { ok: null, mis: null };
      const i = Number(a.choice), ok = Number(sc.correct) === i;
      return { ok, mis: ok ? null : ((sc.misconceptions || [])[i] || null) };
    }
    if (sc.mode === "type") {
      if (sc.long) return { ok: null, mis: null };
      const m = match(sc, marks, a.text || "");
      return { ok: m.kind === "ok", mis: m.kind === "wrong" ? (m.w?.misconception || null) : null };
    }
    return { ok: null, mis: null };
  };
  const finals = new Map<string, { name: string; slide: number; k: number; a: any; again: boolean }>();
  for (const a of S.answers) {
    if (a.k >= 10000) continue;   // check questions are counted below
    const slide = a.k >= 1000 ? a.k - 1000 : a.k, key = who(a) + "|" + slide, prev = finals.get(key);
    if (!prev || a.k >= 1000) finals.set(key, { name: who(a), slide, k: a.k, a, again: a.k >= 1000 });
  }
  type Stu = { name: string; answered: number; judged: number; right: number; sureWrong: number; votedAgain: number; typed: number; mis: Map<string, number>; checks: number; checksRight: number };
  const stu = new Map<string, Stu>();
  const row = (n: string): Stu => {
    if (!stu.has(n)) stu.set(n, { name: n, answered: 0, judged: 0, right: 0, sureWrong: 0, votedAgain: 0, typed: 0, mis: new Map(), checks: 0, checksRight: 0 });
    return stu.get(n)!;
  };
  for (const f of finals.values()) {
    const s = row(f.name), sc = S.scenes[f.slide];
    s.answered++;
    if (f.again) s.votedAgain++;
    if (sc?.mode === "type" && f.a.text) s.typed++;
    const j = judge(sc, marksFor(f.k), f.a);
    if (j.ok !== null) {
      s.judged++;
      if (j.ok) s.right++;
      else { if (f.a.conf === 0) s.sureWrong++; if (j.mis) s.mis.set(j.mis, (s.mis.get(j.mis) || 0) + 1); }
    }
  }
  for (const a of S.answers) {
    if (a.k < 10000) continue;
    const slide = Math.floor((a.k - 10000) / 100), route = S.scenes[slide]?.routes?.[(a.k - 10000) % 100];
    const j = judge(route?.check, marksFor(a.k), a);
    if (j.ok === null) continue;
    const s = row(who(a));
    s.checks++;
    if (j.ok) s.checksRight++;
  }
  const studentsSorted = [...stu.values()].sort((x, y) => x.name.localeCompare(y.name, "en-GB"));
  const pctOf = (a: number, b: number) => b ? Math.round(100 * a / b) + "%" : "–";
  const topMis = (s: Stu) => [...s.mis.entries()].sort((x, y) => y[1] - x[1]).slice(0, 2).map(([m]) => esc(m)).join("; ");
  const engageHtml = studentsSorted.length ? `<h3 style="color:#1E3A5F;margin:18px 0 6px">Engagement and success</h3>
    <p style="margin:0 0 6px;font-size:13px;color:#475569">Answered: slides answered out of ${Q} questions on the board. Correct: right answers out of judged answers.</p>
    <table style="border-collapse:collapse;width:100%;font-size:14px" cellpadding="4">
    <tr style="text-align:left;border-bottom:1px solid #cbd5e1"><th>Student</th><th>Answered</th><th>Correct</th><th>Sure but wrong</th><th>Voted again</th><th>Checks right</th><th>Main misconception</th></tr>` +
    studentsSorted.map(s => `<tr><td>${esc(s.name)}</td><td>${s.answered}/${Q}</td><td>${s.judged ? `${s.right}/${s.judged} (${pctOf(s.right, s.judged)})` : "–"}</td><td>${s.sureWrong}</td><td>${s.votedAgain}</td><td>${s.checks ? `${s.checksRight}/${s.checks}` : "–"}</td><td>${topMis(s)}</td></tr>`).join("") + `</table>` : `<h3 style="color:#1E3A5F;margin:18px 0 6px">Engagement and success</h3><p style="margin:0 0 6px">No student answers on this board.</p>`;
  const boardJson = {
    kind: "board", version: 1, deck: S.deck, class: classOf(Number(S.year), String(S.group)), opened_at: S.opened_at,
    questions: Q, devices: S.devices ?? null, prep: S.prep ?? null,
    students: studentsSorted.map(s => ({ name: s.name, answered: s.answered, questions: Q, judged: s.judged, right: s.right,
      percent_correct: s.judged ? Math.round(100 * s.right / s.judged) : null, sure_but_wrong: s.sureWrong, voted_again: s.votedAgain,
      typed_answers: s.typed, checks: s.checks, checks_right: s.checksRight,
      misconceptions: [...s.mis.entries()].sort((x, y) => y[1] - x[1]).map(([m, n]) => ({ misconception: m, count: n })) })),
    answers: [...finals.values()].map(f => ({ student: f.name, slide: f.slide + 1, round: f.k >= 1000 ? 2 : 1,
      correct: judge(S.scenes[f.slide], marksFor(f.k), f.a).ok, choice: f.a.choice ?? null, text: f.a.text ?? null,
      confidence: f.a.conf == null ? null : CONF[f.a.conf] ?? null })),
  };
  const b64 = (s: string) => { let bin = ""; for (const x of new TextEncoder().encode(s)) bin += String.fromCharCode(x); return btoa(bin); };
  const fileDate = (Number.isNaN(Date.parse(S.opened_at)) ? new Date() : new Date(S.opened_at)).toISOString().slice(0, 10);
  const attachments = [{ filename: `board-${S.deck}-${boardJson.class}-${fileDate}.json`.replace(/[^A-Za-z0-9._-]/g, "-"), content: b64(JSON.stringify(boardJson, null, 1)) }];

  const cls = classOf(Number(S.year), String(S.group));
  const date =new Date(S.opened_at).toLocaleDateString("en-GB", { timeZone: "Europe/London", weekday: "short", day: "numeric", month: "short" });
  const prep = S.prep ? `<p style="margin:0 0 6px">Prep: ${S.prep.p75} of ${S.devices} devices reached 75%, ${S.prep.p100} finished.</p>` : "";
  const followHtml = follow.size ? `<h3 style="color:#1E3A5F;margin:18px 0 6px">Follow up next lesson</h3><ul style="margin:0;padding-left:18px">` +
    [...follow.entries()].sort((x, y) => y[1].size - x[1].size).map(([m, n]) => `<li><b>${esc(m)}</b> (${n.size}): ${[...n].map(esc).join(", ")}</li>`).join("") + `</ul>` : "";
  const sureHtml = confWrong.size ? `<h3 style="color:#1E3A5F;margin:18px 0 6px">Sure, but wrong</h3><ul style="margin:0;padding-left:18px">` +
    [...confWrong.entries()].map(([n, q]) => `<li>${esc(n)}: ${esc(q.join(", "))}</li>`).join("") + `</ul>` : "";
  const html = `<div style="font-family:Arial,sans-serif;max-width:680px">
    <h2 style="color:#1E3A5F;margin:0 0 4px">Class board summary</h2>
    <p style="margin:0 0 6px"><b>${esc(cls)}</b> · ${esc(S.deck)} · ${esc(date)}</p>${prep}
    ${engageHtml}${followHtml}${sureHtml}<h3 style="color:#1E3A5F;margin:18px 0 0">Every question</h3>${blocks.length ? blocks.join("") : `<p style="margin:0">No student answers to show.</p>`}
    <p style="color:#475569;font-size:13px;margin-top:12px">The attached JSON file has the same figures for every student and answer. Drop it into the offline dashboard.</p>
    <p style="color:#64748b;font-size:12px;margin-top:16px">Sent when the board ended. The website has now deleted every answer and name from this board.</p></div>`;
  const send = await fetch("https://api.resend.com/emails", {
    method: "POST", headers: { Authorization: `Bearer ${Deno.env.get("RESEND_API_KEY")}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from: "Abity Board <board@abity.co.uk>", to: [S.email], subject: `Board · ${S.deck}: ${cls} ${date}${S.demo ? " · demo" : ""}`, html, attachments }),
  });
  if (!send.ok) { console.error("email", send.status, (await send.text()).slice(0, 300)); return reply(req, { error: "The summary email couldn't be sent." }, 502); }
  return reply(req, { ok: true, sent: true });
});
