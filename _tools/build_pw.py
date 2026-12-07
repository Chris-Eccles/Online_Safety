"""Build prep work (PW) notes sheets: python3 _tools/build_pw.py [lesson id ...]  (no ids = every file in _tools/pw/).
Each _tools/pw/<lesson id>.py holds the sheet's content in the approved Caesar/Vernam format (two-sided A4):
front = header, 3 steps, Cornell grid (blank cue column, headed note sections with prompts), summary;
back = key terms with an "in my own words" column, a worked example to complete, 4 check questions, examiner tip,
"still unsure about" box, confidence after video / after lesson, teacher check stamp.
Output: gcse/pw/<lesson id>.html (served as /gcse/pw/<lesson id>), styled by gcse/pw.css, and the lesson id is added to
built.pw in the course's sow file so admin shows the PW button."""
import os, sys, json, glob, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC, OUT = os.path.join(HERE, "pw"), os.path.join(ROOT, "gcse", "pw")
SOWF = {"alevel": "sow/alevel.json", "gcse": "sow/gcse.json", "gcse3": "sow/gcse3.json"}

def load(lid):
    spec = importlib.util.spec_from_file_location(lid.replace("-", "_"), os.path.join(SRC, lid + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def check(lid, M):
    errs = []
    if len(M.SECTIONS) != 4: errs.append("needs 4 note sections")
    if not 5 <= len(M.TERMS) <= 7: errs.append("needs 5 to 7 key terms")
    if len(M.QUESTIONS) != 4: errs.append("needs 4 check questions")
    if errs: raise SystemExit(lid + ": " + "; ".join(errs))

def page(lid, M):
    n = len(M.SECTIONS)
    grid = ""
    for i, (h, p) in enumerate(M.SECTIONS):
        last = " last" if i == n - 1 else ""
        grid += f'<div class="cue lined{last}"></div><div class="note{last}"><div class="p"><b>{i + 1} · {h}</b><br><span>{p}</span></div><div class="lined"></div></div>'
    terms = "".join(f"<div>{t}</div><div></div>" for t in M.TERMS)
    qs = ""
    for q, mk, lines in M.QUESTIONS:
        qs += f'<div class="q">{q} <span class="m">[{mk}]</span></div>' + '<div class="wl"></div>' * lines
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="any">
<title>{M.TITLE}: prep notes sheet</title>
<link rel="stylesheet" href="/gcse/pw.css">
</head>
<body>
<div class="bar">{M.LESSON} · two-sided A4 <button type="button" onclick="window.print()">Print</button></div>
<section class="page">
  <div class="hd"><div><div class="kick">{M.KICKER}</div><h1>{M.TITLE}</h1></div>
    <div class="who"><div>Name<i></i></div><div>Class<i></i>Date<i></i></div></div></div>
  <div class="steps"><div><b>1 · During the video and prep</b><br>Make notes under each heading. The prompts tell you what to look for.</div>
    <div><b>2 · Straight after</b><br>Write a question in the cue column for each section.</div>
    <div><b>3 · To finish</b><br>Write the summary, then do the back.</div></div>
  <div class="cornell" style="grid-template-rows:auto repeat({n},minmax(0,1fr))"><div class="th">Cue questions</div><div class="th">Notes</div>{grid}</div>
  <div class="box summary"><div class="bh"><b>Summary</b><span>{M.SUMMARY}</span></div><div class="lined"></div></div>
  <div class="ft"><span>Revise: cover the notes, answer each cue out loud, then check.</span><span>Front</span></div>
</section>
<section class="page">
  <div class="hd"><div class="kick">{M.TITLE} · Back</div><div class="ft">{M.SPEC}</div></div>
  <div class="terms"><div class="th">Key term</div><div class="th">In my own words</div>{terms}</div>
  <div class="box ex"><div class="bh"><b>{M.EXAMPLE_TITLE}</b><span>{M.EXAMPLE_NOTE}</span></div>{M.EXAMPLE}</div>
  <div class="lower">
    <div class="box qs"><div class="bh"><b>Check questions</b></div>{qs}</div>
    <div class="side"><div class="tip"><b>Examiner tip</b><br>{M.TIP}</div><div class="unsure"><b>Still unsure about…</b></div></div>
  </div>
  <div class="conf"><div><b>Confidence after prep</b><span>1 2 3 4 5</span></div><div><b>Confidence after lesson</b><span>1 2 3 4 5</span></div><div class="stamp"><i>Teacher<br>check</i></div></div>
</section>
</body>
</html>
"""

def main(ids):
    ids = ids or sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(SRC, "*.py")))
    os.makedirs(OUT, exist_ok=True)
    for lid in ids:
        M = load(lid); check(lid, M)
        open(os.path.join(OUT, lid + ".html"), "w").write(page(lid, M))
        sf = os.path.join(ROOT, SOWF[M.COURSE]); s = json.load(open(sf))
        b = s.setdefault("built", {}).setdefault("pw", [])
        if lid not in b: b.append(lid); b.sort(); json.dump(s, open(sf, "w"), ensure_ascii=False, indent=0)
        print("built gcse/pw/" + lid + ".html")

if __name__ == "__main__": main(sys.argv[1:])
