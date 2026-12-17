"""Merge _tools/help_dec17.py into each worksheet source's HELP dict (adds entries only; existing help is kept)."""
import os, re, json, importlib.util, sys
sys.path.insert(0, os.path.dirname(__file__))
from help_dec17 import H
SRC = os.path.join(os.path.dirname(__file__), "gcse_ws")
for lid, add in H.items():
    p = os.path.join(SRC, lid + ".py"); s = open(p, encoding="utf-8").read()
    m = re.search(r"^HELP = \{\n(.*?)^\}\n", s, re.S | re.M)
    assert m, lid
    have = set(int(k) for k in re.findall(r"^ (\d+):", m.group(1), re.M))
    lines = "".join(f" {k}: {json.dumps(v, ensure_ascii=False)},\n" for k, v in sorted(add.items()) if k not in have)
    s = s[:m.end(1)] + lines + s[m.end(1):]
    open(p, "w", encoding="utf-8").write(s)
    print(lid, len(add), "added")
