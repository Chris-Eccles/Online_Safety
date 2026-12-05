"""Python twins of the prep page's Term 3 labs (gcse/prep.js), so a build can prove every lab challenge can be won
and every worked answer is right. Also used by the worksheet, board and homework builders for Boolean algebra and
floating point answers."""
import itertools, re
from fractions import Fraction as Fr

# ---------- Boolean expressions (same grammar as boolParse in prep.js) ----------
def parse(src):
    s = re.sub(r"\s+", "", str(src)).upper().replace("⋅", ".").replace("·", ".").replace("∙", ".").replace("×", ".").replace("⊕", "^"); i = [0]
    def peek(): return s[i[0]] if i[0] < len(s) else ""
    def post(e):
        while peek() == "'": i[0] += 1; e = ("not", e)
        return e
    def prim():
        c = peek()
        if not c: raise ValueError("ends early: " + src)
        if c in "¬~!": i[0] += 1; return post(("not", prim()))
        if c == "(":
            i[0] += 1; e = orr()
            if peek() != ")": raise ValueError("bracket: " + src)
            i[0] += 1; return post(e)
        if c in "ABCD": i[0] += 1; return post(("v", c))
        if c in "01": i[0] += 1; return post(("k", int(c)))
        raise ValueError(f"bad character {c!r} in {src}")
    def andd():
        e = prim()
        while peek() and (peek() in ".*&" or peek() in "ABCD01(¬~!"):
            if peek() in ".*&": i[0] += 1
            e = ("and", e, prim())
        return e
    def xor():
        e = andd()
        while peek() == "^": i[0] += 1; e = ("xor", e, andd())
        return e
    def orr():
        e = xor()
        while peek() == "+": i[0] += 1; e = ("or", e, xor())
        return e
    e = orr()
    if i[0] < len(s): raise ValueError("trailing: " + src)
    return e

def ev(e, v):
    t = e[0]
    if t == "v": return v[e[1]]
    if t == "k": return e[1]
    if t == "not": return 1 - ev(e[1], v)
    a, b = ev(e[1], v), ev(e[2], v)
    return a & b if t == "and" else a | b if t == "or" else a ^ b

def letters(e, o=None):
    o = set() if o is None else o
    if e[0] == "v": o.add(e[1])
    for x in e[1:]:
        if isinstance(x, tuple): letters(x, o)
    return o

def ops(e): return 0 if e[0] in "vk" else 1 + sum(ops(x) for x in e[1:] if isinstance(x, tuple))

def not_on_letters(e):
    if e[0] == "not": return e[1][0] == "v"
    return all(not_on_letters(x) for x in e[1:] if isinstance(x, tuple))

def same(a, b):
    a, b = (parse(a) if isinstance(a, str) else a), (parse(b) if isinstance(b, str) else b)
    vs = sorted(letters(a) | letters(b))
    return all(ev(a, dict(zip(vs, bits))) == ev(b, dict(zip(vs, bits))) for bits in itertools.product((0, 1), repeat=len(vs)))

def table(expr, vs="ABC"):
    e = parse(expr); return [ev(e, dict(zip(vs, bits))) for bits in itertools.product((0, 1), repeat=len(vs))]

# ---------- floating point: mantissa and exponent both two's complement, point after the first mantissa bit ----------
def tc(bits):
    n = len(bits); return int(bits, 2) - (1 << n if bits[0] == "1" else 0)

def fp_value(m, e):
    """Exact value (Fraction) of mantissa bits m and exponent bits e."""
    mant = Fr(tc(m), 1 << (len(m) - 1)); x = tc(e)
    return mant * (Fr(2) ** x)

def normalised(m): return m[0] != m[1]

def fp_all(mb, eb):
    for a in range(1 << mb):
        m = format(a, f"0{mb}b")
        if not normalised(m): continue
        for b in range(1 << eb):
            e = format(b, f"0{eb}b"); yield m, e, fp_value(m, e)

def fp_encode(x, mb, eb):
    """Closest normalised representation of x (ties: the first found). Returns (m, e, value)."""
    x = Fr(x); return min(fp_all(mb, eb), key=lambda t: (abs(t[2] - x), t[0], t[1]))

def fp_exact(x, mb, eb):
    m, e, v = fp_encode(x, mb, eb)
    return (m, e) if v == Fr(x) else None

def fp_extremes(mb, eb):
    vals = [v for _, _, v in fp_all(mb, eb)]
    return {"max": max(vals), "mostneg": min(vals), "minpos": min(v for v in vals if v > 0), "leastneg": max(v for v in vals if v < 0)}

def fp_is(m, e, x):
    """Stop the build if mantissa m and exponent e don't make x (used by the floating point preps, worksheets and decks)."""
    v = fp_value(m, e); assert v == Fr(x), f"{m} {e} is {v}, not {x}"; return v

def fp_closest(x, m, e, mb=8, eb=4):
    """Stop the build unless (m, e) is normalised and the closest normalised value to x."""
    bm, be, v = fp_encode(x, mb, eb); assert (m, e) == (bm, be), f"closest to {x} is {bm} {be} ({v}), not {m} {e}"; return v

def tc_bits(n, bits):
    assert -(1 << (bits - 1)) <= n < (1 << (bits - 1)), (n, bits)
    return format(n % (1 << bits), f"0{bits}b")

# ---------- table labs: keys and functional dependencies, computed from the rows ----------
def unique(rows, cols): return len({tuple(r[c] for c in cols) for r in rows}) == len(rows)

def is_key(T, names):
    cs = [T["cols"].index(n) for n in names]
    return unique(T["rows"], cs) and all(not unique(T["rows"], [c for c in cs if c != d]) for d in cs) if len(cs) > 1 else unique(T["rows"], cs)

def determines(T, frm, to):
    cs, t, m = [T["cols"].index(n) for n in frm], T["cols"].index(to), {}
    for r in T["rows"]:
        k = tuple(r[c] for c in cs)
        if m.setdefault(k, r[t]) != r[t]: return False
    return True

def check_lab(L):
    """Problems with a table, logic or fp lab (empty list = every challenge can be won)."""
    errs, kind = [], L.get("kind")
    for c in L.get("challenges", []):
        r = c.get("result")
        if kind == "table":
            T = L["table"]
            if any(len(row) != len(T["cols"]) for row in T["rows"]): errs.append("table rows/columns don't match")
            if r == "key" and not is_key(T, c["cols"]): errs.append(f"{c['cols']} is not a minimal key in the data")
            elif r == "notkey" and unique(T["rows"], [T["cols"].index(n) for n in c["cols"]]): errs.append(f"{c['cols']} has no duplicates in the data")
            elif r == "dep" and not determines(T, c["from"], c["to"]): errs.append(f"{c['from']} does not determine {c['to']} in the data")
            elif r not in ("key", "notkey", "dep"): errs.append(f"table result {r}")
        elif kind == "logic":
            if r in ("simplify", "demorgan"):
                if not same(c["a"], c["answer"]): errs.append(f"{c['answer']} is not equivalent to {c['a']}")
                if r == "simplify" and ops(parse(c["answer"])) > c["max"]: errs.append(f"{c['answer']} uses more than {c['max']} operators")
                if r == "demorgan" and not not_on_letters(parse(c["answer"])): errs.append(f"{c['answer']} has NOT over a bracket")
            elif r == "differ":
                if same(c["a"], c["b"]): errs.append(f"{c['a']} and {c['b']} never differ")
            else: errs.append(f"logic result {r}")
        elif kind == "fp":
            mb, eb = L.get("m", 8), L.get("e", 4)
            if r == "make":
                if c.get("norm"):
                    if fp_exact(c["value"], mb, eb) is None: errs.append(f"{c['value']} has no exact normalised form")
                elif not any(fp_value(format(a, f"0{mb}b"), format(b, f"0{eb}b")) == Fr(c["value"]) for a in range(1 << mb) for b in range(1 << eb)): errs.append(f"{c['value']} can't be stored")
            elif r == "extreme":
                if c.get("which") not in ("max", "mostneg", "minpos", "leastneg"): errs.append("extreme which")
            elif r != "closest": errs.append(f"fp result {r}")
    return errs
