// node _tools/test_planner.js
const P = require("../planner-core.js"), A = require("assert"), fs = require("fs");
const mk = o => Object.assign({ tt: {}, slot: {}, event: {}, todo: {}, set: {} }, o);
let C = P.calendar(mk({}));
// School days per term must match the counts Kent prints: weekdays, less bank holidays
const want = { 2026: [39, 35, 30, 24, 34, 33], 2027: [38, 35, 29, 30, 28, 35] };
for (const t of C.terms) { let n = 0; for (let d = t.s; d <= t.e; d = P.add(d, 1)) if (!C.closed(d)) n++; A.equal(n, want[t.y][t.t - 1], `${t.y} T${t.t}`); }
A.equal(C.week("2027-01-06").wk, 1); A.equal(C.nextDay("2026-12-24"), "2027-01-04");
A.equal(C.ab("2026-12-28"), null);
C = P.calendar(mk({ set: { "ab-2026": { mon: "2027-01-04", w: "A" } } }));
A.equal(C.ab("2027-01-04"), "A"); A.equal(C.ab("2027-01-11"), "B"); A.equal(C.ab("2026-12-14"), "B"); A.equal(C.ab("2027-02-08"), "B"); A.equal(C.ab("2027-02-22"), "A");
// Lessons onto slots: Year 12 Paper 2, 4 lessons a fortnight, Term 3
const L = JSON.parse(fs.readFileSync(__dirname + "/../sow/alevel.json")).years["12"].lessons.filter(l => l.term === 3);
const tt = { "A-1-1": { g: "x" }, "A-3-2": { g: "x" }, "B-2-4": { g: "x" }, "B-5-5": { g: "x" }, "A-1-2": { t: "CCF" } };
const base = { tt, set: { "ab-2026": { mon: "2027-01-04", w: "A" } } };
const run = o => { const p = mk(Object.assign({}, base, o)), c = P.calendar(p); return P.plan(p, c, "x", 2026, 3, L); };
let r = run({}); A.equal(r.rows.length, 12); A.equal(r.left.length, 0); A.equal(r.rows[0].date, "2027-01-04"); A.equal(r.rows[2].date, "2027-01-12"); A.equal(r.rows[2].lesson.id, L[2].id);
r = run({ slot: { "2027-01-06-2": { m: 1 } } }); A.equal(r.rows[1].missed, true); A.equal(r.rows[2].lesson.id, L[1].id); A.equal(r.left.length, 1); A.equal(r.left[0].id, L[11].id);
r = run({ slot: { "2027-01-06-2": { t: "Test" } } }); A.equal(r.rows[1].lesson, null); A.equal(r.rows[2].lesson.id, L[1].id);
r = run({ slot: { "2027-01-04-1": { l: L[3].id } } }); A.equal(r.rows[1].lesson.id, L[4].id); A.equal(r.left.length, 0); A.equal(r.rows[11].lesson, null);
r = run({ event: { a: { type: "inset", title: "INSET", d: "2027-01-04", off: true } } }); A.equal(r.rows[0].closed, "INSET"); A.equal(r.rows[1].lesson.id, L[0].id);
r = run({ event: { a: { type: "exam", title: "Mocks", d: "2027-01-04", off: true, g: "other" } } }); A.equal(r.rows[0].lesson.id, L[0].id);
r = run({ tt: {} }); A.equal(r.dated, false); A.equal(r.rows.length, 12); A.equal(r.rows[2].mon, "2027-01-11");
// Typed lines, as if today were Thu 24 Dec 2026
const T = "2026-12-24", G = [{ id: "x", alt: ["12A2", "12A"] }, { id: "q", alt: ["7Q"] }];
const t = (s, w) => { const o = P.parse(s, T, G); for (const k in w) A.deepEqual(o[k], w[k], `${s} → ${k}: ${o[k]}`); };
t("INSET 5 Feb", { kind: "inset", d: "2027-02-05", off: true, title: "INSET" });
t("Year 12 mocks 14-18 Jan", { kind: "exam", d: "2027-01-14", e: "2027-01-18", title: "Year 12 mocks" });
t("Trip to Bletchley 30 March - 2 April", { kind: "trip", d: "2027-03-30", e: "2027-04-02", title: "Trip to Bletchley" });
t("Parents' evening Thurs 21st January", { kind: "meeting", d: "2027-01-21", title: "Parents' evening" });
t("Mark the 12A mocks by Friday", { kind: "todo", d: "2026-12-25", g: "x", title: "Mark the 12A mocks" });
t("Reports due 12/2", { kind: "deadline", d: "2027-02-12" });
t("7Q assessment 3/2/27", { kind: "exam", d: "2027-02-03", g: "q", title: "7Q assessment" });
t("Print PW sheets tomorrow", { kind: "todo", d: "2026-12-25", title: "Print PW sheets" });
t("Order micro:bits", { kind: "todo", d: null, title: "Order micro:bits" });
t("Open evening next Tuesday", { kind: "meeting", d: "2026-12-29" });
t("Jan 14 year 11 exam", { kind: "exam", d: "2027-01-14", title: "Year 11 exam" });
t("31 Feb thing", { kind: "todo", d: null });
t("Exam 28 Dec to 4 Jan", { d: "2026-12-28", e: "2027-01-04" });
t("May need a new laptop", { kind: "todo", d: null });
t("School closed 01/02/2027 to 03/02/2027", { d: "2027-02-01", e: "2027-02-03", kind: "inset" });
t("Monday 11 January meeting", { d: "2027-01-11", title: "Meeting" });
console.log("planner core: all checks passed");
