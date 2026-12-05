// prep-done: emails the teacher when a student reaches 10% (started), 75% and then 100% of a prep page's XP.
// The student's device sends its sign-in code, the name typed on the device, the prep and its progress. The group and the
// teacher's email come from the database (site_prep_note), which also makes sure each milestone is emailed only once
// per device and prep. No name is kept by the website: the email is the record.
// Secrets: RESEND_API_KEY. SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY are built in. Deploy with verify_jwt off (the
// browser sends no JWT; the sign-in code is checked here).
import { createClient } from "npm:@supabase/supabase-js@2";

const ORIGINS = [/^https:\/\/(www\.)?abity\.co\.uk$/, /^https:\/\/abity-home-[a-z0-9-]+-chris-eccles-projects\.vercel\.app$/];
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });

function cors(req: Request): Record<string, string> {
  const o = req.headers.get("Origin") || "";
  return { "Access-Control-Allow-Origin": ORIGINS.some(r => r.test(o)) ? o : "https://abity.co.uk",
    "Access-Control-Allow-Headers": "apikey, content-type, authorization, x-client-info", "Access-Control-Allow-Methods": "POST, OPTIONS", "Vary": "Origin" };
}
const reply = (req: Request, body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { ...cors(req), "Content-Type": "application/json" } });
const clip = (s: unknown, n: number) => String(s ?? "").slice(0, n);
const esc = (s: unknown) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]!));
const nameCase = (s: string) => s.trim().replace(/\s+/g, " ").toLowerCase().replace(/(^|[\s'’-])(\p{L})/gu, (_m, a, b) => a + b.toUpperCase());
// "12A P2" for an A Level paper group (stored as A2), "9M" otherwise
const classOf = (year: number, group: string) => /^[A-Z][12]$/.test(group) && year >= 12 ? `${year}${group[0]} P${group[1]}` : `${year}${group}`;

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(req) });
  if (req.method !== "POST") return reply(req, { error: "Use POST." }, 405);
  let b: any;
  try { const raw = await req.text(); if (raw.length > 4000) return reply(req, { error: "Too much data." }, 413); b = JSON.parse(raw); }
  catch { return reply(req, { error: "Bad request." }, 400); }

  const token = clip(b.token, 80), page = clip(b.page, 60), level = Number(b.level);
  if (!/^[0-9a-f]{48}$/.test(token)) return reply(req, { error: "Open this prep from your class link first.", signin: true }, 401);
  if (!/^[a-z0-9-]{3,40}$/.test(page) || ![10, 75, 100].includes(level)) return reply(req, { error: "Bad request." }, 400);
  const name = nameCase(clip(b.name, 60));
  if (name.length < 3 || !name.includes(" ")) return reply(req, { error: "Type your first name and surname." }, 400);

  const { data: n, error } = await db.rpc("site_prep_note", { p_token: token, p_page: page, p_level: level });
  if (error || !n) return reply(req, { error: "Couldn't reach the website." }, 502);
  if (n.dup) return reply(req, { ok: true, already: true });
  if (n.signin) return reply(req, { error: "Open this prep from your class link first.", signin: true }, 401);
  if (n.wait) return reply(req, { error: "Too many updates from this device. Try again later." }, 429);
  if (!n.ok || !n.email) return reply(req, { error: "Bad request." }, 400);

  const title = clip(b.title, 120), xp = Math.max(0, Math.floor(Number(b.xp) || 0)), max = Math.max(1, Math.floor(Number(b.max) || 1));
  const pct = Math.min(100, Math.round(100 * xp / max));
  const done = (Array.isArray(b.done) ? b.done : []).slice(0, 12).map((x: unknown) => clip(x, 60));
  const left = (Array.isArray(b.left) ? b.left : []).slice(0, 12).map((x: unknown) => clip(x, 60));
  const quiz = b.quiz && Number.isFinite(Number(b.quiz.score)) ? `${Math.floor(Number(b.quiz.score))}/${Math.floor(Number(b.quiz.of) || 0)}` : "";
  const cls = classOf(Number(n.year), String(n.group));
  const when = new Date().toLocaleString("en-GB", { timeZone: "Europe/London", weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  const subject = `Prep · ${title || page}: ${name} (${cls}) ${level === 100 ? "complete" : level === 75 ? "75%" : "started"}${n.demo ? " · demo" : ""}`;
  const html = `<div style="font-family:Arial,sans-serif;max-width:600px">
    <h3 style="color:#1E3A5F;margin:0 0 6px">${level === 100 ? "Prep complete" : level === 75 ? "Prep 75% done" : "Prep started (10%)"}</h3>
    <p style="margin:0 0 10px"><b>${esc(name)}</b> · ${esc(cls)} · ${esc(title || page)}</p>
    <p style="margin:0 0 10px">${xp} of ${max} XP (${pct}%) · ${esc(when)}${quiz ? ` · quiz ${esc(quiz)}` : ""}</p>
    ${done.length ? `<p style="margin:0 0 4px"><b>Done:</b> ${done.map(esc).join(", ")}</p>` : ""}
    ${left.length ? `<p style="margin:0 0 4px"><b>Still to do:</b> ${left.map(esc).join(", ")}</p>` : ""}
    <p style="color:#64748b;font-size:12px;margin-top:14px">Sent automatically from abity.co.uk/gcse/${esc(page)}. One email each at 10%, 75% and 100% per student device.</p></div>`;

  const send = await fetch("https://api.resend.com/emails", {
    method: "POST", headers: { Authorization: `Bearer ${Deno.env.get("RESEND_API_KEY")}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from: "Abity Prep <prep@abity.co.uk>", to: [n.email], subject, html }),
  });
  if (!send.ok) {
    console.error("email", send.status, (await send.text()).slice(0, 300));
    await db.rpc("site_prep_unnote", { p_token: token, p_page: page, p_level: level });
    return reply(req, { error: "Couldn't send just now. It will try again." }, 502);
  }
  return reply(req, { ok: true });
});
