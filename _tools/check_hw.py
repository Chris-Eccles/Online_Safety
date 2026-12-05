#!/usr/bin/env python3
"""Homework checker for hw.abity.co.uk. Usage: python3 check_hw.py homework.txt
Exit code 0 = ready to hand over. Any ERROR must be fixed. WARN lines need a look."""
import sys, re

text = open(sys.argv[1], encoding="utf-8").read().replace("\r\n", "\n")
lines = text.split("\n")
errors, warns = [], []
E, W = errors.append, warns.append
BLOOM = {"remember", "understand", "apply", "analyse", "analyze", "evaluate", "create"}

if len(text) > 50000: E("File is over 50,000 characters.")
first = next((l for l in lines if l.strip()), "")
if not first.startswith("Title:"): E('First line must be "Title: …".')
if re.search(r"#[0-9A-Fa-f]{6}|<[a-z]+[ >]", text): E("Plain text only: no HTML or colours.")

qs, cur, heading, prev_blank = [], None, None, True
for i, raw in enumerate(lines, 1):
    l = raw.rstrip()
    m = re.match(r"^(\d{1,2})[.)]\s+(.*)$", l)
    if m and (prev_blank or cur is None):
        cur = dict(n=int(m.group(1)), line=i, text=m.group(2), body=[], section=heading)
        qs.append(cur); prev_blank = False; continue
    prev_blank = not l.strip()
    if m and cur is not None:
        E("Line %d: a line starting '%s' inside question %d may be read as a new question. Use '- ' bullets or reword." % (i, m.group(1) + ".", cur["n"]))
    if l.startswith("## "):
        heading = l[3:].strip(); cur = None; continue
    if re.fullmatch(r"\s*(-{3,}|={3,})\s*", l):
        E("Line %d: lines of dashes or === end a question. Remove them." % i); continue
    if cur is not None:
        if l.strip().lower() in BLOOM: E("Line %d: a Bloom word alone on a line becomes a heading. Use '## %s' or reword." % (i, l.strip()))
        cur["body"].append((i, l))

if not qs: E('No questions found. Number each question like "1. What is…".')
for k, q in enumerate(qs, 1):
    if q["n"] != k: E("Question numbering must run 1, 2, 3… with no gaps (found %d where %d was expected)." % (q["n"], k))
total = 0
counts = dict(mcq=0, tf=0, quick=0, written=0, code=0, examiner=0)
for q in qs:
    head = q["text"]
    mm = re.search(r"\[(\d+)(?:\s*marks?)?\]", head)
    if not mm: E("Q%d (line %d): put the marks at the end of the question line, e.g. [2]." % (q["n"], q["line"])); marks = 1
    else: marks = int(mm.group(1))
    total += marks
    allbody = [l for _, l in q["body"]]
    cut = next((j for j, l in enumerate(allbody) if re.match(r"^Follow[\s-]*up\s*:", l, re.I)), len(allbody))
    body, fubody = allbody[:cut], allbody[cut:]
    fus = [l for l in fubody if re.match(r"^Follow[\s-]*up\s*:", l, re.I)]
    fuas = [l for l in fubody if re.match(r"^Follow[\s-]*up\s+(?:answer|mark\s*scheme)\s*:", l, re.I)]
    if len(fuas) < len(fus): E("Q%d: every 'Follow-up:' needs a 'Follow-up answer:' with '- point (1)' lines." % q["n"])
    if len(fus) > 2: W("Q%d: only one follow-up is set per student; more than two per question is unnecessary." % q["n"])
    opts = [l for l in body if re.match(r"^[A-D]\)\s", l)]
    ans = [l for l in body if re.match(r"^Answer:", l)]
    ms = [l for l in body if re.match(r"^Mark scheme:", l)]
    typ = [re.match(r"^(?:Type|Marking):\s*(quick|written|code|examiner)\s*$", l, re.I) for l in body if re.match(r"^(?:Type|Marking):", l, re.I)]
    inline = re.search(r"\[(quick|written|code|examiner)\]", head, re.I)
    tag = (typ[0].group(1).lower() if typ and typ[0] else None) or (inline.group(1).lower() if inline else None)
    if any(t is None for t in typ): E("Q%d: the Type line must be exactly 'Type: quick', 'Type: written', 'Type: code' or 'Type: examiner'." % q["n"])
    if re.search(r"^\s*[a-d]\)\s", "\n".join(body), re.M) and not opts: pass
    if opts:
        counts["mcq"] += 1
        letters = [o[0] for o in opts]
        if len(opts) < 2: E("Q%d: multiple choice needs at least two options A) B)…" % q["n"])
        a = ans[0][7:].strip() if ans else ""
        if not re.fullmatch(r"[A-D]", a) or a not in letters: E("Q%d: multiple-choice answer must be one of the option letters, e.g. 'Answer: B'." % q["n"])
        if tag: W("Q%d: multiple choice doesn't need a Type line." % q["n"])
        continue
    if ans and re.fullmatch(r"Answer:\s*(True|False)\s*", ans[0]) and not tag:
        counts["tf"] += 1; continue
    if tag is None:
        E("Q%d (line %d): typed question needs 'Type: quick', 'Type: written', 'Type: code' or 'Type: examiner' on the line under it." % (q["n"], q["line"])); continue
    if tag == "code":
        counts["code"] += 1
        if not any(re.match(r"^Starter(\s*code)?\s*:", l, re.I) for l in body): W("Q%d: code question has no 'Starter:' code, so students start from an empty editor." % q["n"])
        if not any(re.match(r"^Test\s*:.*->", l, re.I) for l in body): W("Q%d: add 'Test: input -> expected output' lines so students can check their code." % q["n"])
        if not ms: E("Q%d: code question needs 'Mark scheme:' followed by '- point (1)' lines." % q["n"])
        continue
    if tag == "examiner":
        counts["examiner"] += 1
        for nm, rx in [("Original: question [marks]", r"^Original(\s*question)?\s*:.*\[\d+"), ("Candidate", r"^Candidate(\s*answer)?\s*:"), ("Shown scheme", r"^Shown\s*scheme\s*:"), ("Examiner mark", r"^Examiner\s*mark\s*:\s*\d"), ("Examiner comment", r"^Examiner\s*comment\s*:")]:
            if not any(re.match(rx, l, re.I) for l in body): E("Q%d: be-the-examiner question needs a '%s' line." % (q["n"], nm))
        if marks < 2: W("Q%d: a be-the-examiner question worth 1 mark only checks the mark given, not the explanation. Use [2] or more." % q["n"])
        continue
    if tag == "quick":
        counts["quick"] += 1
        if not ans or not ans[0][7:].strip(): E("Q%d: quick question needs 'Answer: value' (alternatives separated by |)." % q["n"])
        else:
            for a in [x.strip() for x in ans[0][7:].split("|") if x.strip()]:
                if len(a) > 40 or len(a.split()) > 4: E("Q%d: quick answer '%s…' looks like a description. Give only accepted answers separated by |; use Type: written for anything needing explanation." % (q["n"], a[:30]))
        if ms: E("Q%d: quick questions have an Answer: line, not a Mark scheme." % q["n"])
        if marks > 2: W("Q%d: a quick question worth %d marks is all-or-nothing. If method marks matter, make it written." % (q["n"], marks))
    else:
        counts["written"] += 1
        if not ms and not ans: E("Q%d: written question needs 'Mark scheme:' followed by '- point (1)' lines." % q["n"])
        pts = [l for l in body if re.match(r"^\s*-\s", l)]
        if ms and not pts: E("Q%d: put each mark-scheme point on its own '- ' line." % q["n"])
        if re.search(r"^\s*\d+[.)]\s", "\n".join(l for l in allbody), re.M): E("Q%d: numbered lines inside a question can be read as new questions. Use '- ' bullets." % q["n"])
        if marks >= 3 and not fus: W("Q%d: a %d-mark written question has no 'Follow-up:' task, so the AI will write one if needed." % (q["n"], marks))
        got = sum(int(x) for x in re.findall(r"\((\d+)\)", "\n".join(pts)))
        if got and got < marks and not re.search(r"max\s*\d+|level", "\n".join(body), re.I):
            W("Q%d: mark-scheme points add to %d but the question is worth %d. Add points or 'max %d'." % (q["n"], got, marks, marks))
    if re.search(r"^[A-D]\)", "\n".join(body), re.M): E("Q%d: capital A) B) lines become multiple-choice options. Use (a) (b) in lower case." % q["n"])

for x in warns: print("WARN ", x)
for x in errors: print("ERROR", x)
print("\n%s: %d questions, %d marks (%d multiple choice, %d true/false, %d quick, %d written, %d code, %d be-the-examiner)" % (
    "FAIL" if errors else "PASS", len(qs), total, counts["mcq"], counts["tf"], counts["quick"], counts["written"], counts["code"], counts["examiner"]))
sys.exit(1 if errors else 0)
