"""Build GCSE prep pages for abity.co.uk: python3 _tools/build_gcse_prep.py [lesson id ...]  (no ids = every file in _tools/gcse_prep/).
Each _tools/gcse_prep/<lesson id>.py holds COURSE, SPEC, LESSON and PAGE, in the Env Sci pre-learning format (watch, ideas,
labs, sort, quiz, exam, flips, think). Extras: a third sort box ("c"), lab kinds "ipo" (cash machine), "cipher" (Caesar and Vernam) and "code" (CodeBox tasks
with tests), and VIDEO (a path under /gcse/video/, left out until the video is made: the page then shows a video slot).
Output: gcse/<lesson id>.html (served as /gcse/<lesson id>). Engine: gcse/prep.js with gcse/prep.css.
The build stops with a list of problems if a page breaks a rule, so a faulty page never goes live."""
import mark_bank, labcheck, sys, os, re, json, html, glob, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, "gcse_prep")
BANNED = ["delve", "let's dive", "unlock", "journey", "in today's digital age", "it's important to note", "not just", "embark", "dive in", "seamless"]

def walk(v):
    if isinstance(v, str): yield v
    elif isinstance(v, dict):
        for x in v.values(): yield from walk(x)
    elif isinstance(v, (list, tuple)):
        for x in v: yield from walk(x)

def check(lid, M):
    P, errs = M.PAGE, []
    for k in ("title", "ranks", "watch", "ideas", "sort", "quiz", "exam", "flips", "think"):
        if k not in P: errs.append("missing " + k)
    if errs: raise SystemExit(lid + ": " + "; ".join(errs))
    for c in [P["watch"]["predict"], P["watch"]["defcheck"]] + [c for m in P["ideas"] for c in m.get("checks", [])]:
        t = c.get("type", "choice")
        if t == "choice" and not (0 <= c["answer"] < len(c["options"]) and c.get("right") and c.get("wrong")): errs.append(f"{c['q'][:40]}: choice answer/right/wrong")
        if t == "order" and len(c["steps"]) < 3: errs.append(f"{c['q'][:40]}: order needs 3+ steps")
        if t == "input" and not c.get("accept"): errs.append(f"{c['q'][:40]}: input needs accept")
    s = P["sort"]; bins = "ABC" if s.get("c") else "AB"
    for card in s["cards"]:
        if len(card) != 3 or card[1] not in bins: errs.append(f"sort card {card[0]}: needs [text, {'/'.join(bins)}, why]")
    for b in bins:
        if sum(1 for c in s["cards"] if c[1] == b) < 2: errs.append(f"sort box {b} has fewer than 2 cards")
    if len(P["quiz"]) < 8: errs.append("quiz needs 8+ questions")
    for q in P["quiz"]:
        if len(q) != 3 or len(q[1]) != 4 or len(set(q[1])) != 4: errs.append(f"quiz {q[0][:40]}: [question, 4 different options with the right one first, why]")
    for x in P["exam"]:
        if not (x.get("m") and x.get("scheme")): errs.append(f"exam {x['q'][:40]}: needs m and a mark scheme")
    for L in P.get("labs", []):
        if not L.get("challenges"): errs.append(f"lab {L.get('title')}: needs challenges")
        if L.get("kind") == "code":
            for c in L["challenges"]:
                if not c.get("tests"): errs.append(f"code task {c['text'][:40]}: needs tests")
        if L.get("kind") == "ipo":
            for c in L["challenges"]:
                if c.get("result") not in ("cash", "pin", "kept", "funds", "nocard", "noamt"): errs.append(f"ipo challenge {c['text'][:40]}: result")
        if L.get("kind") == "cipher":
            A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; caesar = lambda t, n: "".join(A[(A.index(c) + n) % 26] if c in A else c for c in t.upper())
            for c in L["challenges"]:
                if c.get("result") not in ("caesar", "cdecrypt", "crack", "vernam", "vdecrypt", "short", "reuse"): errs.append(f"cipher challenge {c['text'][:40]}: result")
                if c.get("result") == "caesar" and not (c.get("plain") and isinstance(c.get("shift"), int)): errs.append(f"cipher challenge {c['text'][:40]}: needs plain and shift")
            K = L.get("crack")
            if K and caesar(K["plain"], K["shift"]) != K["cipher"]: errs.append(f"crack: {K['plain']} with key {K['shift']} is {caesar(K['plain'], K['shift'])}, not {K['cipher']}")
        if L.get("kind") in ("table", "logic", "fp"):
            errs += [f"lab {L.get('title')}: {e}" for e in labcheck.check_lab(L)]
            for c in L["challenges"]:
                if not c.get("result"): errs.append(f"lab challenge {c['text'][:40]}: result")
        for x in L.get("explain", []):
            if not x.get("scheme"): errs.append(f"lab explain {x['q'][:40]}: needs a mark scheme")
    for t in walk(P):
        low = t.lower()
        for b in BANNED:
            if b in low: errs.append(f"AI phrasing '{b}' in: {t[:50]}")
    if errs: raise SystemExit(lid + ": " + "; ".join(errs))

def build(lid):
    sp = importlib.util.spec_from_file_location("p", os.path.join(SRC, lid + ".py")); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
    check(lid, M)
    data = dict(M.PAGE); data["slug"] = lid; data["level"] = "alevel" if getattr(M, "COURSE", "") == "alevel" else ""; data["minutes"] = getattr(M, "MINUTES", 6)
    data["lang"] = getattr(M, "CODE_LANG", "cs" if getattr(M, "COURSE", "") == "alevel" else "py")
    if getattr(M, "VIDEO", ""): data["video_url"] = M.VIDEO
    data["ws"] = os.path.exists(os.path.join(HERE, "gcse_ws", lid + ".py"))
    data, bank = mark_bank.split_prep(data); mark_bank.save(bank)   # mark schemes stay on the server
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#6A4AF0">
<title>{html.escape(M.PAGE['title'])}: Prep</title>
<link rel="stylesheet" href="/gcse/prep.css">
<style>body{{background:linear-gradient(180deg,{M.PAGE.get('tint', '#EBE7FD')} 0,#fff 380px)}}</style>
<script src="/a11y.js" defer></script>
<script src="/theme.js"></script>
</head>
<body>
<header class="top">
  <div class="top-inner">
    <div class="brand"><a href="/group" style="font-weight:800;color:var(--teal);text-decoration:none;font-size:.85rem">← My work</a><span style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><b>{html.escape(M.PAGE['title'])}</b><a class="wsbtn shut" id="wsbtn" hidden><svg class="li" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h9l4 4v14H6zM15 3v4h4M9 12h7M9 16h7"/></svg><span>Worksheet</span></a><a class="wsbtn shut" id="boardbtn" aria-disabled="true" title="Your teacher opens the class board in the lesson"><svg class="li" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18v11H3zM9 20h6M12 16v4"/></svg><span>Class board</span></a></span><small>{html.escape(M.LESSON)} · Prep</small></div>
    <div class="xpwrap"><div class="xprow"><span class="rank" id="rank">{html.escape(M.PAGE['ranks'][0])}</span><span id="xptext">0 XP</span></div><div class="xpbar"><i id="xpbar"></i></div></div>
  </div>
  <nav class="chips" id="chips"></nav>
</header>
<main id="main"></main>
<footer>Progress saves in this browser. <button class="linkbtn" id="resetAll">Start again from zero</button></footer>
<div id="toast"><span>⭐</span><span id="toastText"></span></div>
<script>const DATA={js};</script>
<script src="/api.js"></script>
<script src="/gcse/prep.js"></script>
</body>
</html>"""
    open(os.path.join(ROOT, "gcse", lid + ".html"), "w").write(page)
    sp_ = os.path.join(ROOT, "sow", getattr(M, "COURSE", "gcse2") + ".json")
    if os.path.exists(sp_):
        sow = json.load(open(sp_)); b = sow.setdefault("built", {}).setdefault("prep", [])
        if lid not in b: b.append(lid); b.sort(); json.dump(sow, open(sp_, "w"), ensure_ascii=False, indent=0)
    print("built prep", lid, len(page) // 1024, "KB")

if __name__ == "__main__":
    for lid in (sys.argv[1:] or [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(SRC, "*.py")))]): build(lid)
