"""Split a prep page or worksheet into what the browser may see and what only the server may see.

The public page keeps everything needed to show and auto-check questions, but no mark schemes. The bank holds the
mark schemes, the full question text the AI examiner is given, the marks and (for worksheets) every answer key, so
the server can mark checks and hand-ins without trusting anything the browser sends except the student's answer.
Banks are written to _tools/mark_bank/<page>.json (not committed) and loaded into the database with
python3 _tools/push_bank.py <page> ...  (prints SQL)."""
import json, os, re, html as H

HERE = os.path.dirname(os.path.abspath(__file__)); BANK = os.path.join(HERE, "mark_bank")
AI_TYPES = ("written", "rank", "spot", "examiner", "create", "odd", "choose", "debate", "fix", "code", "essay")

def strip(h):
    # an overbar (<span class="ov">) means NOT: keep it as ¬( ) so the AI marker's notes keep the meaning
    h, n = str(h or ""), 1
    while n: h, n = re.subn(r'<span class="ov">([^<]*)</span>', lambda m: "¬(" + m.group(1) + ")", h)
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", str(h or "")))).strip()

def qmarks(q):
    t = q["type"]
    return (len(q["statements"]) if t == "tfn" else len(q["pairs"]) if t == "match" else len(q["items"]) if t == "sort" else
            len(re.findall(r"\{\{", q["text"])) if t == "cloze" else len(q["items"]) - 1 if t == "order" else len(q["correct"]) if t == "multi" else
            q.get("marks", 2) if t == "odd" else q.get("marks", 1))

def _tests_text(tests):
    out = []
    for t in tests or []:
        if isinstance(t, list): out.append(f"{t[0]} -> {t[1]}")
        elif t.get("mustUse"): out.append("code must match " + json.dumps(t["mustUse"]))
        else: out.append(f"{t.get('input', '')} -> {t.get('expect', '')}")
    return "; ".join(out)

def ws_question_text(q, lang):
    """The question as the AI examiner sees it: the same wording the worksheet engine used to send."""
    t = q["type"]
    s = strip(q.get("q", "")) + ("\n" + strip(q["stem"]) if q.get("stem") else "")
    if t == "spot": s += "\nThe paragraph with mistakes: " + strip(q.get("text", ""))
    if t == "examiner":
        s += ("\nBE THE EXAMINER task, not an exam answer: the student was shown a candidate's answer and asked to give it a mark and explain that mark. "
              "Mark only how well their explanation judges the candidate's answer against the mark scheme and the real examiner; do not mark it as an answer "
              "to the exam question, and in 'improve' never ask them to add topic content. "
              f"Original question [{q['origMarks']}]: {strip(q['original'])}\nCandidate answer: {q['candidate']}\nMark scheme shown: {strip(q['shown'])}\n"
              f"The real examiner gave {q['exMark']}/{q['origMarks']}: {q['comment']}")
    if q.get("criteria"): s += "\nSuccess criteria: " + "; ".join(strip(c) for c in q["criteria"])
    if t == "odd": s += "\nItems: " + "; ".join(strip(i) for i in q["items"]) + ". Mark only the reason given (the choice itself is checked separately)."
    if t == "code": s += f"\nThis is a {'C#' if lang == 'cs' else 'Python'} programming task." + (" Tests (input -> expected output): " + _tests_text(q.get("tests")) if q.get("tests") else "")
    if t == "choose": s += "\nOptions: " + "; ".join(strip(o[0]) + " (" + strip(o[1] if len(o) > 1 else "") + ")" for o in q["options"])
    return s

def split_ws(ws):
    """ws: the worksheet data as the builder makes it. Returns (public, bank)."""
    pub = json.loads(json.dumps(ws)); n = 0; qs = []
    for si, sec in enumerate(pub["sections"]):
        for q in sec["qs"]:
            n += 1; qid = "q" + str(n); t = q["type"]
            item = {"id": qid, "num": n, "stage": sec.get("title") or sec.get("stage", ""), "type": t, "marks": qmarks(q), "short": strip(q.get("q", ""))[:300]}
            # only what marking needs: answer keys for auto-checked types, extra fields for the AI types
            if t == "mcq": item.update(answer=q["answer"], options=[strip(o)[:120] for o in q["options"]])
            elif t == "tfn": item["truth"] = [bool(x[1]) for x in q["statements"]]
            elif t == "sort": item.update(bins=q["bins"], key=[x[1] for x in q["items"]])
            elif t == "cloze": item["gaps"] = re.findall(r"\{\{(.*?)\}\}", q["text"])
            elif t == "multi": item["correct"] = q["correct"]
            elif t == "quick": item.update(accept=q["accept"], tol=q.get("tol"))
            elif t == "odd": item.update(items=[strip(i) for i in q["items"]], answer=q["answer"])
            elif t == "choose": item["options"] = [strip(o[0]) for o in q["options"]]
            elif t == "code": item["starter"] = q.get("starter", "")
            elif t == "rank": item["items"] = [strip(i) for i in q["items"]]
            elif t == "debate": item.update(sideA=q.get("sideA", "For"), sideB=q.get("sideB", "Against"))
            elif t == "essay": item["options"] = [{"title": strip(o["title"]), "scheme": o.get("scheme", "")} for o in q["options"]]
            elif t == "examiner": item.update({k: (strip(q[k]) if isinstance(q[k], str) else q[k]) for k in ("original", "origMarks", "candidate", "shown", "exMark", "comment")})
            if q["type"] in AI_TYPES:
                item["ai_max"] = item["marks"] - 1 if q["type"] in ("examiner", "odd") else item["marks"]
                item["text"] = ws_question_text(q, ws.get("lang", "py"))
                item["scheme"] = q.get("scheme", "")
            # Teacher-written follow-up tasks (EEF: feedback that leads to a task the student acts on). Server only:
            # if the student drops marks here, hw-submit sets one of these rather than writing its own.
            if q.get("followup"):
                item["followups"] = [{"text": strip(t), "marks": int(m), "answer": a} for t, m, a in q["followup"]]
            qs.append(item)
            q.pop("scheme", None); q.pop("followup", None)
            for o in q.get("options") or []:
                if isinstance(o, dict): o.pop("scheme", None)
    pub.pop("context", None)   # topic notes for the AI examiner: server only
    bank = {"kind": "ws", "page": ws["slug"], "title": ws["title"], "level": ws.get("level", ""), "lang": ws.get("lang", "py"),
            "context": ws.get("context", ""), "total": sum(x["marks"] for x in qs), "questions": qs}
    return pub, bank

def split_prep(data):
    pub = json.loads(json.dumps(data)); items = {}
    for i, x in enumerate(pub.get("exam", [])):
        items["exm" + str(i)] = {"text": strip(x["q"]), "max": x["m"], "scheme": x.pop("scheme", "")}
    for k, L in enumerate(pub.get("labs", [])):
        for j, x in enumerate(L.get("explain", []) or []):
            items[f"lab{k}e{j}"] = {"text": strip(x["q"]), "max": x["m"], "scheme": x.pop("scheme", "")}
    d = data
    ctx = (strip(d["watch"]["definition"]) + "\n" +
           "\n".join(m["heading"] + ": " + " ".join(strip(l.get("html", "")) for l in m["learn"]) for m in d["ideas"]) + "\n" +
           "\n".join(strip(f[0]) + ": " + strip(f[1]) for f in d.get("flips", [])))[:5000]
    bank = {"kind": "prep", "page": "prep:" + data["slug"], "title": data["title"], "level": data.get("level", ""), "lang": data.get("lang", "py"),
            "context": ctx, "items": items}
    return pub, bank

def save(bank):
    os.makedirs(BANK, exist_ok=True)
    name = bank["page"].replace(":", "-")
    json.dump(bank, open(os.path.join(BANK, name + ".json"), "w"), ensure_ascii=False, indent=1)
