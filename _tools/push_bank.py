"""SQL that loads mark banks into the database (abity.mark_bank) and gives each worksheet its hand-in row in
abity.homeworks (source 'ws', code "w" + page id). python3 _tools/push_bank.py [page ...] > bank.sql
(no pages = every bank in _tools/mark_bank). Run the SQL with the Supabase SQL editor or the Supabase MCP tool."""
import json, os, re, sys, glob, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); BANK = os.path.join(HERE, "mark_bank")

def lit(s, tag="b"):
    assert f"${tag}$" not in s
    return f"${tag}${s}${tag}$"

def sql_for(name):
    B = json.load(open(os.path.join(BANK, name + ".json")))
    out = [f"insert into abity.mark_bank (page, kind, data) values ({lit(B['page'], 'p')}, '{B['kind']}', {lit(json.dumps(B, ensure_ascii=False, separators=(',', ':')))}::jsonb)\n"
           f"  on conflict (page) do update set kind = excluded.kind, data = excluded.data, updated_at = now();"]
    if B["kind"] == "ws":
        sp = importlib.util.spec_from_file_location("w", os.path.join(HERE, "gcse_ws", B["page"] + ".py")); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
        course = getattr(M, "COURSE", "gcse3"); year = int(re.match(r"[ay](\d+)-", B["page"]).group(1))
        paper = (re.search(r"Paper (\d)", M.LESSON) or [None, None])[1] if course == "alevel" else None
        code = ("w" + B["page"].replace("-", ""))[:20]
        data = json.dumps({"kind": "ws", "page": B["page"]})
        out.append(f"insert into abity.homeworks (code, year, title, spec, source, data, student, total, course, paper, open)\n"
                   f"  values ('{code}', {year}, {lit(B['title'], 't')}, {lit(M.SPEC, 's')}, 'ws', '{data}'::jsonb, '{{}}'::jsonb, {B['total']}, '{course}', {paper or 'null'}, true)\n"
                   f"  on conflict (code) do update set title = excluded.title, spec = excluded.spec, total = excluded.total, course = excluded.course, paper = excluded.paper, source = 'ws', open = true;")
    return "\n".join(out)

if __name__ == "__main__":
    names = [a.replace(":", "-") for a in sys.argv[1:]] or [os.path.basename(f)[:-5] for f in sorted(glob.glob(os.path.join(BANK, "*.json")))]
    print("\n".join(sql_for(n) for n in names))
