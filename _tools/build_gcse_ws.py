"""Build GCSE worksheets for abity.co.uk: python3 _tools/build_gcse_ws.py [lesson id ...]  (no ids = every file in _tools/gcse_ws/).
Each _tools/gcse_ws/<lesson id>.py holds TITLE, SPEC, LESSON, MINUTES, CONTEXT (topic notes for the AI marker) and
WS = {"intro": ..., "sections": [...]} in the Env Sci worksheet format, plus the "code" question type.
Output: gcse/ws/<lesson id>.html (served as /gcse/ws/<lesson id>). The engine is gcse/ws.js with gcse/ws.css.
The build stops with a list of problems if a worksheet breaks a rule, so a faulty worksheet never goes live."""
import mark_bank, sys, os, re, json, html, glob, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC, OUT = os.path.join(HERE, "gcse_ws"), os.path.join(ROOT, "gcse", "ws")

TYPES = ("tfn", "match", "mcq", "quick", "written", "rank", "spot", "examiner", "create", "sort", "cloze", "order", "multi", "odd", "choose", "debate", "fix", "code")
AI_TYPES = ("written", "rank", "spot", "examiner", "create", "odd", "choose", "debate", "fix", "code")
NO_HELP = {"mcq", "tfn", "match", "multi", "cloze"}   # simple pick-an-option questions: no help ladder
BANNED = ["delve", "let's dive", "unlock", "journey", "in today's digital age", "it's important to note", "not just", "embark"]

def qmarks(q):
    t = q["type"]
    return (len(q["statements"]) if t == "tfn" else len(q["pairs"]) if t == "match" else len(q["items"]) if t == "sort" else
            len(re.findall(r"\{\{", q["text"])) if t == "cloze" else len(q["items"]) - 1 if t == "order" else len(q["correct"]) if t == "multi" else
            q.get("marks", 2) if t == "odd" else q.get("marks", 1))

def text_of(q):
    return " ".join(str(v) for v in q.values() if isinstance(v, str))

def check(lid, M):
    errs, ws = [], M.WS
    for name in ("TITLE", "SPEC", "LESSON", "CONTEXT"):
        if not getattr(M, name, ""): errs.append(f"missing {name}")
    stages = [s["stage"] for s in ws["sections"]]
    if stages[:3] != ["check", "challenge", "apply"]: errs.append("stages should run check, challenge, apply (then create)")
    for sec in ws["sections"]:
        for q in sec["qs"]:
            t, w = q["type"], q.get("q", "")[:40]
            if t not in TYPES: errs.append(f"{w}: unknown type {t}"); continue
            if t in AI_TYPES and not q.get("scheme"): errs.append(f"{w}: needs a mark scheme")
            if t in AI_TYPES + ("quick",) and t != "odd" and not q.get("marks"): errs.append(f"{w}: needs marks")
            if t == "tfn" and not all(len(x) == 3 and isinstance(x[1], bool) for x in q["statements"]): errs.append(f"{w}: tfn rows need [text, True/False, why]")
            if t == "match" and not all(len(x) == 2 for x in q["pairs"]): errs.append(f"{w}: match pairs")
            if t == "mcq" and not (0 <= q["answer"] < len(q["options"]) and q.get("why")): errs.append(f"{w}: mcq answer/why")
            if t == "quick" and not (q.get("accept") and q.get("why")): errs.append(f"{w}: quick needs accept and why")
            if t == "cloze" and len(re.findall(r"\{\{", q["text"])) < 3: errs.append(f"{w}: cloze needs 3+ gaps")
            if t == "order" and len(q["items"]) < 4: errs.append(f"{w}: order needs 4+ items")
            if t == "odd" and not (0 <= q.get("answer", -1) < len(q["items"]) and q.get("why")): errs.append(f"{w}: odd answer/why")
            if t == "spot" and not q.get("text"): errs.append(f"{w}: spot needs the text with mistakes")
            if t == "examiner" and not all(k in q for k in ("original", "origMarks", "candidate", "shown", "exMark", "comment")): errs.append(f"{w}: examiner fields")
            if t == "examiner" and not (0 <= q["exMark"] <= q["origMarks"] and q["marks"] >= 2): errs.append(f"{w}: examiner marks")
            if t == "create" and not q.get("criteria"): errs.append(f"{w}: create needs success criteria")
            if t == "code" and not (q.get("starter") and q.get("tests")): errs.append(f"{w}: code needs starter and tests")
            for f in q.get("followup", []):
                if not (len(f) == 3 and 1 <= f[1] <= 4 and f[0] and f[2]): errs.append(f"{w}: follow-ups are (task, marks 1-4, mark scheme)")
            if getattr(M, "EEF", False) and t in ("written", "spot", "code") and q.get("marks", 1) >= 3 and not q.get("followup"): errs.append(f"{w}: a {q['marks']}-mark question needs a follow-up task (EEF: feedback leads to a task)")
            # Binary conversions: work the answer out and compare
            if t == "quick":
                m = re.search(r"binary number ([01]{1,8})\b.*denary", q["q"])
                if m and int(m.group(1), 2) not in q["accept"]: errs.append(f"{w}: {m.group(1)} is {int(m.group(1), 2)}, not {q['accept']}")
                m = re.search(r"denary number (\d+) into 8-bit binary", q["q"])
                if m and format(int(m.group(1)), "08b") not in q["accept"]: errs.append(f"{w}: {m.group(1)} is {format(int(m.group(1)), '08b')}")
            if t == "match" and all(re.fullmatch(r"[01]{8}", a) for a, _ in q["pairs"]):
                for a, b in q["pairs"]:
                    if str(int(a, 2)) != b: errs.append(f"{w}: {a} is {int(a, 2)}, not {b}")
            low = text_of(q).lower()
            for b in BANNED:
                if b in low: errs.append(f"{w}: AI phrasing '{b}'")
    errs += check_diff(M, ws)
    if errs: raise SystemExit(lid + ": " + "; ".join(errs))

# Differentiation (Dec 2026): OBJECTIVES = ["Students can ...", ...] (2 or 3), CORE = {objective number: [question numbers]},
# HELP = {question number: [nudge, hint, start]} (2 or 3 steps, HTML allowed). Every question not in CORE is stretch.
# Optional MEDALS = (bronze, silver, gold); by default bronze is 60% of the core points, silver all of them, gold silver
# plus half the stretch points.
def check_diff(M, ws):
    objs = getattr(M, "OBJECTIVES", None)
    if objs is None: return ["missing OBJECTIVES, CORE and HELP (worksheet differentiation)"]
    errs, n = [], sum(len(s["qs"]) for s in ws["sections"])
    core, helps = getattr(M, "CORE", {}), getattr(M, "HELP", {})
    if not 2 <= len(objs) <= 3: errs.append("2 or 3 objectives")
    for o in objs:
        if not o.startswith("Students can "): errs.append(f"objective '{o[:30]}' should start 'Students can'")
    if sorted(core) != list(range(1, len(objs) + 1)): errs.append("CORE needs one entry per objective")
    tagged = [x for v in core.values() for x in v]
    if len(tagged) != len(set(tagged)): errs.append("a question is tagged to two objectives")
    if any(not 1 <= x <= n for x in tagged + list(helps)): errs.append("CORE or HELP names a question that doesn't exist")
    if not all(core.values()): errs.append("every objective needs a core question")
    if len(set(tagged)) >= n: errs.append("at least one question should be stretch")
    for k, v in helps.items():
        if not 2 <= len(v) <= 3 or not all(v): errs.append(f"Q{k}: help needs 2 or 3 steps")
    # every question except simple pick-an-option ones gets a "This is too hard" ladder (Dec 2026)
    k = 0
    for s in ws["sections"]:
        for q in s["qs"]:
            k += 1
            if q["type"] not in NO_HELP and k not in helps: errs.append(f"Q{k} ({q['type']}): needs HELP steps")
    return errs

def apply_diff(M, ws):
    core, helps, n, ctot, stot = getattr(M, "CORE", {}), getattr(M, "HELP", {}), 0, 0, 0
    which = {x: k for k, v in core.items() for x in v}
    for sec in ws["sections"]:
        for q in sec["qs"]:
            n += 1
            if n in which: q["core"] = which[n]; ctot += qmarks(q)
            else: q["stretch"] = 1; stot += qmarks(q)
            if n in helps: q["help"] = helps[n]
    ws["objectives"] = M.OBJECTIVES
    ws["medals"] = list(getattr(M, "MEDALS", (-(-ctot * 6 // 10), ctot, ctot + -(-stot // 2))))

def build(lid):
    sp = importlib.util.spec_from_file_location("w", os.path.join(SRC, lid + ".py")); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
    check(lid, M)
    ws = json.loads(json.dumps(M.WS)); apply_diff(M, ws); ws.update(slug=lid, title=M.TITLE, context=M.CONTEXT, level="alevel" if getattr(M, "COURSE", "") == "alevel" else "",
              lang=getattr(M, "CODE_LANG", "cs" if getattr(M, "COURSE", "") == "alevel" else "py"))
    marks = sum(qmarks(q) for sec in ws["sections"] for q in sec["qs"])
    ws, bank = mark_bank.split_ws(ws); mark_bank.save(bank)   # mark schemes stay on the server
    data = json.dumps(ws, ensure_ascii=False).replace("</", "<\\/")
    page = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<title>{html.escape(M.TITLE)}: Worksheet</title>
<link rel="stylesheet" href="/gcse/ws.css">
<style>body{{--tint:#E8EEF6}}</style>
<script src="/a11y.js" defer></script>
</head>
<body>
<header class="top"><div class="in">
  <div class="brand"><a href="/gcse/{lid}">← Prep: {html.escape(M.TITLE)}</a><b>{html.escape(M.TITLE)}: Worksheet</b><small><span class="lesson">{html.escape(M.LESSON)}</span></small></div>
  <div class="prog" id="prog"><span id="pg-t">0 done</span><span class="bar"><i id="pg"></i></span></div>
</div></header>
<main>
  <div class="intro">
    <p>{ws.get("intro", "")}</p>
    <p class="note">{marks} marks · about {getattr(M, "MINUTES", 45)} minutes. Core questions show what you need to be able to do today; stretch questions push you further and top up your points. Quick questions are checked straight away. Written and code answers get up to three checks from an AI examiner, which tells you what to improve each time. Stuck? Some questions have a "This is too hard" button, and every question has "Ask the teacher". Your answers save in this browser.</p>
  </div>
  <div id="ws"></div>
  <div class="summary" id="summary"></div>
</main>
<footer>Answers save in this browser only. <button id="reset" type="button">Start again</button></footer>
<script>window.WS={data};</script>
<script src="/api.js"></script>
<script src="/gcse/ws.js"></script>
</body>
</html>"""
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, lid + ".html"), "w").write(page)
    # Tell the admin and the group page this worksheet exists (sow/<course>.json, "built": {"ws": [...]})
    sp_ = os.path.join(ROOT, "sow", getattr(M, "COURSE", "gcse2") + ".json")
    if os.path.exists(sp_):
        sow = json.load(open(sp_)); b = sow.setdefault("built", {}).setdefault("ws", [])
        if lid not in b: b.append(lid); b.sort(); json.dump(sow, open(sp_, "w"), ensure_ascii=False, indent=0)
    print("built", lid, marks, "marks", len(page) // 1024, "KB")

if __name__ == "__main__":
    for lid in (sys.argv[1:] or [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(SRC, "*.py")))]): build(lid)
