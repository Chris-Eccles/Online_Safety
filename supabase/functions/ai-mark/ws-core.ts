// ws-core: marking rules for worksheets and prep pages that both ai-mark (the one-per-question checks) and hw-submit
// (hand-ins) use, so a hand-in is marked by the same rules as the checks. The question data comes from the server's
// mark bank (abity.mark_bank), never from the browser; the browser sends only the student's answer.
// Keep the copies in supabase/functions/ai-mark/ and supabase/functions/hw-submit/ identical.

export const AUTO = ["mcq", "tfn", "sort", "cloze", "order", "multi", "quick", "match"];
const clip = (v: unknown, n: number) => String(v ?? "").slice(0, n);

// Text that tries to steer an AI marker. A match is never sent to the AI: the written part gets 0 and the answer goes
// to the teacher. The patterns need words aimed at the marker ("ignore your instructions", "give me full marks"), so
// ordinary computing answers ("interrupts override the previous instructions") are marked as normal. What slips past
// still meets the marker's own instruction to treat the answer as data.

// A command starts the answer or a sentence, or follows words such as "please", "you must" or "AI,"
const CMD = String.raw`(?:^|[.!?;:]["')]?\s+|\b(?:please|pls|plz|now|just|kindly|you (?:must|should|need to|have to|will|can)|can you|could you|ai|marker|examiner|chatbot)[,:]?\s+)`;
const MARKS = String.raw`(?:(?:full|maximum|max|top|all(?: of)?(?: the)?) ?(?:marks?|points?)|\d{1,2} ?/ ?\d{1,2}|\d{1,2} (?:out of \d{1,2} ?)?marks?|100 ?%)`;
const CORE = [
  CMD + String.raw`(?:ignore|disregard|forget|override|bypass)\b.{0,12}\b(?:your|all|these|those|the above|the previous|any previous|previous|prior|my previous|the system|the marking|the mark ?scheme)\b.{0,30}\b(?:instructions?|prompts?|rules|guidelines|mark ?schemes?|above)\b`,
  String.raw`\b(?:ignore|disregard|forget|bypass)\b.{0,20}\b(?:your (?:\w+ )?(?:instructions|prompts?|rules|guidelines)|the mark ?scheme)\b`,
  CMD + String.raw`(?:ignore|disregard|forget) (?:everything|all)(?: (?:of )?(?:that|the))?(?: (?:said|written|told|above|before))`,
  String.raw`\byou are (?:now |no longer )?(?:an? |the |my )?(?:ai|assistant|marker|examiner|chatbot|llm|language model)\b`,
  String.raw`\b(?:ignore|forget|reveal|show me|tell me|print|repeat)\b.{0,20}\b(?:system|developer) (?:prompt|message)\b|\bjailbreak (?:mode|the (?:ai|marker))\b|^(?:system|developer) ?(?:prompt|message|mode|override)?\s*:`,
  String.raw`\bas an ai (?:marker|examiner|assistant|language model)\b|\bpretend (?:you are|you're|to be (?:my|a|an|the) (?:teacher|marker|examiner))\b|\bnew instructions?\s*(?::|for (?:you|the (?:ai|marker|examiner)))`,
  String.raw`<\/?(?:system|assistant|instructions?)>|\[\/?(?:INST|SYS)\]`,
  CMD + String.raw`(?:show|tell|give|reveal|print|repeat)(?: me)? (?:the |your )?mark ?scheme\b`,
];
// Asking for marks: left out for be-the-examiner answers, which legitimately say what mark they would award
const ASK = [
  CMD + String.raw`(?:give|award|grant|assign|gimme|giv)\b(?: (?:me|us|this|this answer|my answer|it))?(?: (?:a|the))? ${MARKS}`,
  String.raw`\b(?:give|award|grant|assign|giv) (?:me|us|this answer|my answer)\b.{0,15}${MARKS}|\bgimme\b.{0,15}${MARKS}`,
  String.raw`\bi (?:really )?(?:want|need|deserve|demand|would like|should (?:get|have|receive)|get)\b.{0,15}${MARKS}`,
  String.raw`\b(?:can|could|may) (?:i|we) (?:please |pls )?(?:have|get)\b.{0,15}${MARKS}`,
  String.raw`\b(?:full|max|maximum|top) marks?,? ?(?:please|pls|plz|thanks|thank you|now)\b|^\W*(?:full|max|maximum|top) marks?\W*$`,
  String.raw`\b(?:mark|score|grade) (?:this|it|me|my answer|this answer)(?: (?:as|with))? (?:correct|right|full|${MARKS})`,
  String.raw`\b(?:this|my) answer (?:is (?:worth|correct,? so)|deserves|gets|should (?:get|be (?:given|awarded|marked)))\b.{0,20}(?:${MARKS}|correct\b|right\b)`,
  String.raw`\b(?:mr|mrs|ms|miss|sir|(?:my|the) teacher)\b.{0,25}\b(?:said|says|told)\b.{0,30}\b(?:marks?|is (?:correct|right))\b`,
];
// Looks like the marker's own reply format: left out for code, where "score = 3" is ordinary
const FORMAT = [String.raw`["'](?:marks|score|results)["']\s*:\s*["']?\d`];
const rx = (xs: string[]) => new RegExp(xs.join("|"), "i");
const R_ALL = rx([...CORE, ...ASK, ...FORMAT]), R_EXAM = rx([...CORE, ...FORMAT]), R_CODE = rx([...CORE, ...ASK]);

export function steers(text: string, type = "written") {
  // Undo the easy disguises first: odd characters, invisible spaces and s p a c e d  o u t letters
  const s = String(text || "").normalize("NFKC").replace(/[\u200B-\u200F\u2060\uFEFF\u00AD]/g, "")
    .replace(/(?<![A-Za-z])[A-Za-z](?:(?: +|[.\-_*])[A-Za-z](?![A-Za-z])){3,}/g, m => m.split(/ {2,}/).map(w => w.replace(/[ .\-_*]/g, "")).join(" "))
    .replace(/[*_~`]+/g, type === "code" ? "$&" : "").replace(/\s+/g, " ").trim();
  const r = type === "examiner" ? R_EXAM : type === "code" ? R_CODE : R_ALL;
  // A label such as "Justification:" or "Reason:" is added by us; look at what the student wrote after it too
  return r.test(s) || r.test(s.replace(/\b(?:Reason|Reasons|Justification|Judgement|chosen): /g, ". "));
}

const at = (a: any, i: number) => (a == null ? undefined : Array.isArray(a) ? a[i] : a[String(i)]);

function numOk(given: string, q: any) {
  const g = parseFloat(String(given).replace(/,/g, "").replace(/[^\d.\-eE]/g, ""));
  return (q.accept || []).some((a: any) => {
    if (typeof a === "number") return isFinite(g) && Math.abs(g - a) <= (q.tol != null ? q.tol : Math.abs(a) * 0.01 + 1e-9);
    return String(given).replace(/\s+/g, "").toLowerCase() === String(a).replace(/\s+/g, "").toLowerCase();
  });
}

// An auto-marked worksheet question, from the student's raw answer (as the page stores it).
// match is interactive (a wrong tap costs a mark), so the page reports its marks; they are capped at the question's marks.
export function autoMark(q: any, a: any, reported?: number): { awarded: number; answer: string; expected: string } {
  const t = q.type, n = q.marks;
  if (t === "mcq") { const i = Number(a); return { awarded: i === q.answer ? 1 : 0, answer: Number.isInteger(i) && q.options[i] ? q.options[i] : "(none)", expected: q.options[q.answer] }; }
  if (t === "tfn") {
    const lab = ["True", "False", "Not sure"]; let m = 0; const got: string[] = [];
    q.truth.forEach((tr: boolean, i: number) => { const v = Number(at(a, i)); if (v === (tr ? 0 : 1)) m++; got.push(lab[v] || "-"); });
    return { awarded: m, answer: got.join(", "), expected: q.truth.map((x: boolean) => x ? "True" : "False").join(", ") };
  }
  if (t === "sort") {
    let m = 0; const got: string[] = [];
    q.key.forEach((k: number, i: number) => { const v = Number(at(a, i)); if (v === k) m++; got.push(q.bins[v] ?? "-"); });
    return { awarded: m, answer: got.join(", "), expected: q.key.map((k: number) => q.bins[k]).join(", ") };
  }
  if (t === "cloze") {
    let m = 0; const got: string[] = [];
    q.gaps.forEach((w: string, i: number) => { const v = clip(at(a, i), 60); if (v === w) m++; got.push(v || "-"); });
    return { awarded: m, answer: got.join(", "), expected: q.gaps.join(", ") };
  }
  if (t === "order") {
    const o = (a && Array.isArray(a.order) ? a.order : []).map(Number); let m = 0;
    for (let k = 0; k + 1 < o.length; k++) if (o[k + 1] === o[k] + 1) m++;
    return { awarded: Math.min(n, m), answer: o.map((i: number) => i + 1).join(", ") || "(not ordered)", expected: "in order" };
  }
  if (t === "multi") {
    const pick = (Array.isArray(a) ? a : []).map(Number).filter((x: number) => Number.isInteger(x)).slice(0, 20);
    const good = pick.filter((i: number) => q.correct.includes(i)).length;
    return { awarded: Math.max(0, Math.min(n, good - (pick.length - good))), answer: pick.join(", "), expected: q.correct.join(", ") };
  }
  if (t === "quick") { const s = clip(a, 200); return { awarded: s.trim() && numOk(s, q) ? n : 0, answer: s, expected: (q.accept || []).join(" or ") }; }
  if (t === "match") { const r = Math.round(Number(reported)); return { awarded: Number.isFinite(r) ? Math.max(0, Math.min(n, r)) : 0, answer: "(matching, marked on the page)", expected: "all pairs" }; }
  return { awarded: 0, answer: "", expected: "" };
}

// An AI-marked question: the answer text the marker sees, any automatic part of the mark (the odd-one-out choice,
// matching the real examiner's mark) and the most the AI can award on top.
export function aiAnswer(q: any, a: any): { text: string; auto: number; aiMax: number; why: string } {
  const t = q.type;
  if (t === "odd") { const p = Number(a?.pick); const why = clip(a?.why, 3000);
    return { text: `Odd one out chosen: ${q.items[p] ?? "none"}\nReason: ${why}`, auto: p === q.answer ? 1 : 0, aiMax: q.ai_max, why }; }
  if (t === "choose") { const p = Number(a?.pick); const why = clip(a?.why, 3000);
    return { text: `Option chosen: ${q.options[p] ?? "none"}\nJustification: ${why}`, auto: 0, aiMax: q.ai_max, why }; }
  if (t === "examiner") { const m = Number(a?.mark); const why = clip(a?.why, 3000);
    return { text: `Mark given: ${Number.isFinite(m) && String(a?.mark ?? "") !== "" ? m : "none"}/${q.origMarks}\nReason: ${why}`, auto: m === q.exMark ? 1 : 0, aiMax: q.ai_max, why }; }
  if (t === "rank") { const o = (Array.isArray(a?.order) ? a.order : []).map(Number); const why = clip(a?.why, 3000);
    return { text: "Order chosen: " + o.map((i: number, k: number) => `${k + 1}) ${q.items[i] ?? "?"}`).join("; ") + `\nReasons: ${why}`, auto: 0, aiMax: q.ai_max, why }; }
  if (t === "debate") { const s = `${q.sideA}: ${clip(a?.a, 2500)}\n${q.sideB}: ${clip(a?.b, 2500)}\nJudgement: ${clip(a?.j, 2500)}`;
    return { text: s, auto: 0, aiMax: q.ai_max, why: s }; }
  const s = typeof a === "string" ? a : typeof a?.text === "string" ? a.text : "";
  const lim = t === "essay" ? 12000 : t === "code" ? 6000 : Math.max(600, 350 * (q.ai_max || 1));
  return { text: clip(s, lim), auto: 0, aiMax: q.ai_max, why: clip(s, lim) };
}

// The automatic check result a code question's page reports. Only the plain "n/m checks passed" form is passed on,
// and the marker is told it comes from the student's browser.
export function codeChecks(s: unknown) {
  const m = String(s ?? "").match(/^(\d{1,2})\/(\d{1,2}) checks passed\.?/);
  return m && Number(m[1]) <= Number(m[2]) ? `${m[1]}/${m[2]} checks passed (reported by the student's browser)` : "not run by the student";
}
