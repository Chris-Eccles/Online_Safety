"""Shared steps for full-lesson board decks built to the lesson template (_tools/lesson_template.md).
A deck builder (e.g. _tools/build_board_a12_t3.py) makes its slides, then calls finish(), which:
  - attaches each slide's background info and minutes (and checks the minutes add up to 60 or fewer),
  - spreads the right answers across the shapes (wrong options keep their misconceptions),
  - writes _tools/board_decks/<id>.json and a migration that adds (or updates) the deck in abity.board_decks,
  - runs the same checker and template warnings the teacher laptop uses (_tools/check_deck.js) and stops on any problem."""
import json, os, random, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

def tf(prompt, correct, title="Check question"):
    """True/false check question. correct: 0 = true, 1 = false."""
    return {"title": title, "mode": "tf", "prompt": prompt, "correct": correct}

def _move(q, target, rng):
    n = len(q["options"]); mis = q.get("misconceptions") or [None] * n
    pairs = list(zip(q["options"], mis)); right = pairs.pop(q["correct"]); rng.shuffle(pairs); pairs.insert(target, right)
    q["options"] = [p[0] for p in pairs]; q["correct"] = target
    if q.get("misconceptions"): q["misconceptions"] = [p[1] for p in pairs]

def spread(S, seed):
    """Every shapes question is written with the right answer first; this moves it to a varied position."""
    rng = random.Random(seed); order = [2, 0, 3, 1, 1, 3, 0, 2, 3, 2, 0, 1]; k = [0]
    def nxt():
        t = order[k[0] % len(order)]; k[0] += 1; return t
    for sc in S:
        qs = ([sc] if sc.get("mode") == "shapes" else []) + [r["check"] for r in sc.get("routes", []) if r.get("check", {}).get("mode") == "shapes"]
        for q in qs:
            assert q["correct"] == 0, q.get("title", q.get("prompt"))
            _move(q, nxt(), rng)
            if q.get("misconceptions"): assert q["misconceptions"][q["correct"]] is None

def finish(lid, title, S, info, minutes, catchup, migration, seed=7):
    for sc in S:
        assert sc["title"] in info, "no info for " + sc["title"]
        assert sc["title"] in minutes, "no minutes for " + sc["title"]
        sc["info"] = info[sc["title"]]; sc["minutes"] = minutes[sc["title"]]
        assert "?" not in sc.get("script", ""), "question mark in script: " + sc["title"]
        for r in sc.get("routes", []): assert "?" not in r.get("script", ""), "question mark in route script: " + r["label"]
    total = sum(minutes[s["title"]] for s in S); assert 50 <= total <= 60, f"{lid}: {total} minutes"
    spread(S, seed)
    deck = {"title": title, "course": "alevel", "prep": lid, "catchup": catchup, "scenes": S}
    path = os.path.join(HERE, "board_decks", lid + ".json")
    json.dump(deck, open(path, "w"), ensure_ascii=False, indent=1)
    meta = json.dumps({"prep": lid, "catchup": catchup}, ensure_ascii=False)
    js = json.dumps(S, ensure_ascii=False, separators=(",", ":"))
    sql = (f"-- Full-lesson teacher-board deck for {lid} (built by _tools/build_board_a12_t3.py to the lesson template). Adds or updates it.\n"
           "do $do$ declare s jsonb := $deck$" + js + "$deck$::jsonb; m jsonb := $meta$" + meta + "$meta$::jsonb; begin\n"
           "  update abity.board_decks set scenes = s, meta = m where title = $t$" + title + "$t$;\n"
           "  if not found then insert into abity.board_decks (title, course, scenes, meta) values ($t$" + title + "$t$, 'alevel', s, m); end if;\nend $do$;\n")
    open(os.path.join(ROOT, "supabase", "migrations", migration), "w").write(sql)
    r = subprocess.run(["node", os.path.join(HERE, "check_deck.js"), path], capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode: raise SystemExit(f"{lid}: the deck breaks the checker or the lesson template (see above)")
    routes = sum(len(s.get("routes", [])) for s in S)
    print(f"{lid}: {len(S)} slides, {routes} routes, {total} minutes")
