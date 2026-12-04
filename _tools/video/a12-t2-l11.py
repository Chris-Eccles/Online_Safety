"""Explainer video v2: Encryption, Caesar and Vernam (AQA 7517 4.5.6.10), in the Env Sci video style
(dark background, Latin Modern serif, orange titles, Kokoro bm_fable voice at 24 kHz, 960x540 at 30 fps).
Everything appears only when the narration reaches it: each narration segment is a cue.
python3 a12-t2-l11.py [scene numbers...]   then   python3 a12-t2-l11.py --join"""
import sys, os, subprocess, math, json, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 960, 540, 30
OUT = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f"{OUT}/parts", exist_ok=True)
LM = "/usr/share/texmf/fonts/opentype/public/lm/"
BG = (13, 16, 21); WHITE = (236, 236, 236); GREY = (150, 156, 166); ORANGE = (224, 160, 90)
GREEN = (131, 193, 103); BLUE = (88, 196, 221); RED = (252, 98, 85); YELLOW = (247, 217, 111)
_f = {}
def F(size, kind="r"):
    k = (size, kind)
    if k not in _f: _f[k] = ImageFont.truetype(LM + {"r": "lmroman10-regular.otf", "b": "lmroman10-bold.otf", "i": "lmroman10-italic.otf", "m": "lmmono10-regular.otf"}[kind], size)
    return _f[k]

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def mix(c, a): return tuple(int(BG[i] + (c[i] - BG[i]) * a) for i in range(3))

class Canvas:
    def __init__(s): s.im = Image.new("RGB", (W, H), BG); s.d = ImageDraw.Draw(s.im)
    def text(s, xy, txt, size=28, col=WHITE, a=1.0, kind="r", anchor="mm", write=1.0):
        if a <= 0: return
        f = F(size, kind)
        if write < 1:   # write-on: reveal left to right
            bb = s.d.textbbox(xy, txt, font=f, anchor=anchor); w = bb[2] - bb[0]
            layer = Image.new("RGB", (W, H), BG); ImageDraw.Draw(layer).text(xy, txt, font=f, fill=mix(col, a), anchor=anchor)
            x1 = int(bb[0] + w * ease(write)) + 1
            if x1 > bb[0]: s.im.paste(layer.crop((bb[0] - 2, bb[1] - 4, x1, bb[3] + 4)), (bb[0] - 2, bb[1] - 4))
            return
        s.d.text(xy, txt, font=f, fill=mix(col, a), anchor=anchor)
    def line(s, p, q, col=GREY, w=2, a=1.0, grow=1.0):
        if a <= 0 or grow <= 0: return
        g = ease(grow); q2 = (p[0] + (q[0] - p[0]) * g, p[1] + (q[1] - p[1]) * g)
        s.d.line([p, q2], fill=mix(col, a), width=w)
    def arrow(s, p, q, col=GREY, w=2, a=1.0, grow=1.0):
        if a <= 0 or grow <= 0: return
        g = ease(grow); q2 = (p[0] + (q[0] - p[0]) * g, p[1] + (q[1] - p[1]) * g); s.line(p, q2, col, w, a)
        ang = math.atan2(q2[1] - p[1], q2[0] - p[0])
        for da in (2.6, -2.6): s.d.line([q2, (q2[0] + 11 * math.cos(ang + da), q2[1] + 11 * math.sin(ang + da))], fill=mix(col, a), width=w)
    def box(s, xy, col=GREY, a=1.0, w=2, fill=None, r=8):
        if a <= 0: return
        s.d.rounded_rectangle(xy, r, outline=mix(col, a), width=w, fill=mix(fill, a) if fill else None)
    def title(s, txt, a=1.0, y=46):
        s.text((W // 2, y), txt, 34, WHITE, a)

def fade(t, start, dur=0.6): return ease((t - start) / dur)
def outfade(t, end, dur=0.5): return 1 - ease((t - end) / dur)

# ---------------- scenes ----------------
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def caesar(t, n): return "".join(A[(A.index(ch) + n) % 26] if ch in A else ch for ch in t)
b8 = lambda x: format(x, "08b")
def hops(t, starts, d=0.45): return sum(ease((t - s) / d) for s in starts)   # how far a marker has hopped
def runs(v, y, parts, size, col, a=1.0):
    """Centred line made of (text, superscript?) parts, e.g. 4 × 10 with a raised 26."""
    if a <= 0: return
    ws = [v.d.textbbox((0, 0), tx, font=F(int(size * .62) if up else size))[2] for tx, up in parts]; x = W // 2 - sum(ws) / 2
    for (tx, up), w in zip(parts, ws):
        v.d.text((x, y - (size * .42 if up else 0)), tx, font=F(int(size * .62) if up else size), fill=mix(col, a), anchor="lm"); x += w
def ring(v, xy, r, col, a=1.0, w=3):
    if a > 0: v.d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), outline=mix(col, a), width=w)

# 1. Title
def s1(t, c):
    v = Canvas()
    v.text((W // 2, 150), "Encryption", 54, ORANGE, write=(t - 0.2) / 1.6)
    v.line((300, 192), (660, 192), ORANGE, 2, 1, (t - 1.2) / 1.0)
    v.text((W // 2, 232), "The Caesar cipher and the Vernam cipher", 26, GREY, fade(t, 1.4))
    items = ["1.  Ciphers, plaintext and keys", "2.  Caesar, and how to break it", "3.  Vernam, and perfect security"]
    for i, it in enumerate(items): v.text((300, 300 + i * 40), it, 25, WHITE, fade(t, c[1 + i]), anchor="lm")
    v.text((W // 2, 500), "AQA A Level Computer Science · 4.5.6.10", 18, GREY, fade(t, 1.4) * 0.8)
    return v

# 2. Four words
def s2(t, c):
    v = Canvas(); v.title("Four words to know", fade(t, 0))
    a1, a2, a3, a4, a5 = (fade(t, c[i]) for i in range(1, 6))
    v.box((60, 200, 260, 280), GREEN, a1); v.text((160, 226), "Plaintext", 24, GREEN, a1); v.text((160, 258), "ATTACK AT DAWN", 18, WHITE, a1)
    v.arrow((270, 240), (370, 240), GREY, 2, a2, (t - c[2]) / .8)
    v.box((380, 200, 580, 280), ORANGE, a2); v.text((480, 226), "Cipher", 24, ORANGE, a2); v.text((480, 258), "the algorithm", 18, GREY, a2)
    v.box((420, 330, 540, 380), YELLOW, a3); v.text((480, 355), "Key", 24, YELLOW, a3); v.arrow((480, 328), (480, 288), YELLOW, 2, a3, (t - c[3]) / .8)
    v.arrow((590, 240), (690, 240), GREY, 2, a4, (t - c[4]) / .8)
    v.box((700, 200, 900, 280), BLUE, a4); v.text((800, 226), "Ciphertext", 24, BLUE, a4); v.text((800, 258), "DWWDFN DW GDZQ", 18, WHITE, a4)
    v.text((W // 2, 440), "Symmetric: the same key encrypts and decrypts", 26, WHITE, a5)
    v.text((W // 2, 476), "Caesar and Vernam are both symmetric ciphers", 20, GREY, a5)
    return v

# 3. Caesar: H hops to K one place at a time, then the rest of HELLO
X0, CW = 63, 32.6
def strip(v, t, start, y=150, hi=None):
    for i, ch in enumerate(A):
        col = WHITE
        v.text((X0 + i * CW, y), ch, 24, col, fade(t, start + i * .02))
def s3(t, c):
    v = Canvas(); v.title("The Caesar cipher", fade(t, 0))
    v.text((W // 2, 90), "Shift every letter the same number of places. The number is the key.", 21, GREY, fade(t, c[0]))
    strip(v, t, c[0] + .3)
    v.text((W // 2, 252), "Key = 3", 24, YELLOW, fade(t, c[1]))
    # hop marker from H (7) to K (10)
    if t >= c[2]:
        pos = 7 + hops(t, [c[3], c[4], c[5]]); x = X0 + pos * CW
        ring(v, (x, 150), 20, ORANGE, fade(t, c[2]) * outfade(t, c[6] - .2))
        for k, s_ in enumerate([c[3], c[4], c[5]]):
            v.text((X0 + (8 + k) * CW, 121), str(k + 1), 20, ORANGE, fade(t, s_ + .3) * outfade(t, c[6] - .2))
    word, enc = "HELLO", caesar("HELLO", 3)
    when = [c[5], c[6], c[7], c[7] + 1.2, c[8]]
    for i, (p, q) in enumerate(zip(word, enc)):
        x = 330 + i * 75; a = fade(t, c[1]); k = fade(t, when[i] + .3)
        v.text((x, 320), p, 40, GREEN, a); v.arrow((x, 344), (x, 390), GREY, 2, k, (t - when[i] - .3) / .5); v.text((x, 418), q, 40, BLUE, k)
        v.text((x + 22, 367), "+3", 15, GREY, k * .8, anchor="lm")
    v.text((210, 320), "Plaintext", 20, GREEN, fade(t, c[1]), anchor="rm"); v.text((210, 418), "Ciphertext", 20, BLUE, fade(t, c[5] + .3), anchor="rm")
    v.text((W // 2, 490), "To decrypt, shift every letter back by the key: K, H, O, O, R becomes HELLO.", 20, WHITE, fade(t, c[9]))
    return v

# 4. Wrap-round on a circle: Y + 4 = C
def s4(t, c):
    v = Canvas(); v.title("Wrapping round", fade(t, 0))
    cx, cy, R = 300, 295, 185
    def pt(i, r=R): ang = -math.pi / 2 + i * 2 * math.pi / 26; return (cx + r * math.cos(ang), cy + r * math.sin(ang))
    for i, ch in enumerate(A):
        v.text(pt(i), ch, 24, WHITE, fade(t, c[1] + i * .05))
    ring(v, (cx, cy), R - 28, GREY, fade(t, c[1] + 1.3) * .35, 1)
    v.arrow(pt(25, R - 28), pt(0.6, R - 28), ORANGE, 2, fade(t, c[1] + 1.4), (t - c[1] - 1.4) / .6)
    if t >= c[2]:
        pos = 24 + hops(t, [c[3], c[4], c[5], c[6]])
        ring(v, pt(pos), 20, ORANGE, fade(t, c[2]))
        for k, s_ in enumerate([c[3], c[4], c[5], c[6]]):
            v.text(pt(25 + k, R + 34), str(k + 1), 20, ORANGE, fade(t, s_ + .3))
    v.text((720, 200), "Y  + 4", 40, GREEN, fade(t, c[2]))
    v.text((720, 260), "Y, Z, A, B, C", 26, GREY, fade(t, c[3]))
    v.text((720, 320), "Y  →  C", 40, BLUE, fade(t, c[6] + .4))
    e = fade(t, c[7])
    v.box((520, 380, 925, 500), RED, e, 2)
    v.text((722, 408), "Most Caesar slips are on the letter", 19, WHITE, e); v.text((722, 434), "that wraps round (AQA examiners)", 19, WHITE, e)
    v.text((722, 472), "In code:  (24 + 4) MOD 26 = 2  →  C", 19, YELLOW, fade(t, c[7] + 2.5))
    return v

# 5. Brute force, one key at a time
CIP5 = caesar("MEET AT NOON", 7)
def s5(t, c):
    v = Canvas(); v.title("Breaking Caesar 1: brute force", fade(t, 0))
    v.text((W // 2, 96), "Only 25 useful keys, so try every one.", 21, GREY, fade(t, c[0]))
    a = fade(t, c[1]); v.text((300, 150), "Intercepted:", 22, GREY, a, anchor="rm"); v.text((320, 150), CIP5, 30, BLUE, a, anchor="lm")
    starts = [c[2], c[3], c[4], c[4] + .7, c[4] + 1.4, c[4] + 2.1, c[5]]
    for k in range(1, 8):
        y = 196 + (k - 1) * 36; g = fade(t, starts[k - 1], .3)
        v.text((330, y), f"Key {k}:", 22, GREY, g, anchor="rm"); v.text((350, y), caesar(CIP5, -k), 26, GREEN if k == 7 else WHITE, g, anchor="lm")
        if k < 7: v.text((620, y), "nonsense", 18, RED, g * .7, anchor="lm")
    hl = fade(t, c[5] + .5); y7 = 196 + 6 * 36
    v.box((340, y7 - 20, 600, y7 + 20), GREEN, hl, 2); v.text((620, y7), "makes sense", 18, GREEN, hl, anchor="lm")
    v.text((W // 2, 490), "A computer tries all 25 keys in a fraction of a second.", 22, YELLOW, fade(t, c[6]))
    return v

# 6. Frequency analysis on a real sentence
PLAIN6 = "THE ENEMY WILL ENTER THE CITY AT SEVEN THIS EVENING"; KEY6 = 5; CIP6 = caesar(PLAIN6, KEY6)
CNT6 = sorted(((CIP6.count(ch), ch) for ch in set(CIP6) if ch in A), reverse=True)[:8]
assert CNT6[0][1] == "J" and CNT6[0][0] > CNT6[1][0] + 2
def s6(t, c):
    v = Canvas(); v.title("Breaking Caesar 2: frequency analysis", fade(t, 0))
    # English frequencies, small, top left
    a = fade(t, c[0])
    for i, (ch, f) in enumerate([("E", 12.7), ("T", 9.1), ("A", 8.2), ("O", 7.5), ("I", 7.0)]):
        x = 70 + i * 34; h = f * 6 * ease((t - c[0] - .3 - i * .1) / .5)
        if h > 0: v.d.rectangle((x, 205 - h, x + 22, 205), fill=mix(ORANGE if i == 0 else GREY, a))
        v.text((x + 11, 220), ch, 16, WHITE, a)
    v.text((150, 248), "English: E is most common", 16, GREY, a)
    # ciphertext
    b = fade(t, c[1]); half = CIP6[:CIP6.index(" ", 24)], CIP6[CIP6.index(" ", 24) + 1:]
    v.text((630, 110), half[0], 22, BLUE, b, kind="m"); v.text((630, 140), half[1], 22, BLUE, b, kind="m")
    # counts
    for i, (n, ch) in enumerate(CNT6):
        x = 420 + i * 55; g = ease((t - c[2] - .3 - i * .25) / .6); h = n * 18 * g
        col = YELLOW if (ch == "J" and t >= c[3]) else BLUE
        if g > 0: v.d.rectangle((x, 400 - h, x + 36, 400), fill=mix(col, fade(t, c[2])))
        v.text((x + 18, 416), ch, 20, WHITE, fade(t, c[2])); v.text((x + 18, 400 - h - 14), str(n), 16, GREY, g)
    v.text((630, 446), "Letter counts in the ciphertext", 17, GREY, fade(t, c[2]))
    v.text((150, 320), "J is probably E", 26, YELLOW, fade(t, c[3]))
    v.text((150, 362), "E → J is 5 places", 22, WHITE, fade(t, c[4])); v.text((150, 394), "Key = 5", 26, YELLOW, fade(t, c[4] + 1))
    v.text((W // 2, 492), PLAIN6, 22, GREEN, 1.0 if t >= c[5] else 0, write=(t - c[5]) / 3.0)
    return v

# 7. The weakness every substitution cipher shares
SHUF = "QWERTYUIOPASDFGHJKLZXCVBNM"
def s7(t, c):
    v = Canvas(); v.title("The weakness they share", fade(t, 0))
    a = fade(t, c[0])
    for i, ch in enumerate(A):
        x = X0 + i * CW; v.text((x, 130), ch, 22, WHITE, a); v.text((x, 172), SHUF[i], 22, ORANGE, fade(t, c[0] + .4 + i * .03))
    runs(v, 216, [("A random alphabet: 26! is about 4 × 10", 0), ("26", 1), (" keys. Far too many to try.", 0)], 21, GREY, fade(t, c[0] + 1.5))
    word = "SEE THE TREE"; enc = "".join(SHUF[A.index(ch)] if ch in A else " " for ch in word)
    b = fade(t, c[1])
    for i, (p, q) in enumerate(zip(word, enc)):
        x = 270 + i * 38; hi = p == "E"
        v.text((x, 278), p, 30, GREEN, b); v.text((x, 340), q, 30, (YELLOW if hi else BLUE), fade(t, c[1] + .4 + i * .08))
        if hi: v.box((x - 16, 258, x + 16, 362), YELLOW, fade(t, c[1] + 1.5) * .8, 2)
    v.text((W // 2, 392), "Every E becomes T, every time, so the letter counts survive.", 20, WHITE, fade(t, c[2]))
    e = fade(t, c[3])
    v.box((120, 420, 840, 512), RED, e, 2)
    v.text((W // 2, 446), "Exam: the shared weakness is one-to-one letter mapping (frequency analysis).", 18, WHITE, e)
    runs(v, 480, [("\"It has few keys\" earned no mark for a cipher with about 4 × 10", 0), ("26", 1), (" keys.", 0)], 18, RED, e)
    return v

# 8. Vernam works on bits
PH, PK = ord("H"), ord("Z"); PC = PH ^ PK
def bits_row(v, x0, y, bits, col, a, cell=44, box_col=GREY, each=None):
    for i, bt in enumerate(bits):
        x = x0 + i * cell; g = a if each is None else each(i)
        v.box((x - 18, y - 22, x + 18, y + 22), box_col, g * .6, 1); v.text((x, y), bt, 26, col, g)
def s8(t, c):
    v = Canvas(); v.title("The Vernam cipher works on bits", fade(t, 0))
    v.text((W // 2, 100), "Not letters but the binary codes of the characters.", 21, GREY, fade(t, c[0]))
    a = fade(t, c[1])
    v.text((150, 200), "H", 50, GREEN, a); v.arrow((185, 200), (245, 200), GREY, 2, a, (t - c[1]) / .6); v.text((290, 200), "72", 34, WHITE, fade(t, c[1] + 1.5))
    bits_row(v, 400, 200, b8(PH), GREEN, 1, each=lambda i: fade(t, c[2] + .4 + i * .35, .3))
    k = fade(t, c[3])
    v.text((150, 300), "Z", 50, YELLOW, k); v.arrow((185, 300), (245, 300), GREY, 2, k, (t - c[3]) / .6); v.text((290, 300), "90", 34, WHITE, fade(t, c[3] + 1.8))
    bits_row(v, 400, 300, b8(PK), YELLOW, 1, each=lambda i: fade(t, c[3] + 2.4 + i * .1, .3))
    v.text((360, 250), "XOR", 22, ORANGE, fade(t, c[4]), anchor="rm")
    for i in range(8): v.line((400 + i * 44, 226), (400 + i * 44, 274), ORANGE, 2, fade(t, c[4] + .5 + i * .08))
    v.text((W // 2, 420), "Each message bit is combined with the matching key bit.", 22, WHITE, fade(t, c[4] + 1))
    v.text((W // 2, 456), "The key is as long as the message: one key bit for every message bit.", 19, GREY, fade(t, c[4] + 2.5))
    return v

# 9. XOR rules, built up one at a time
def s9(t, c):
    v = Canvas(); v.title("XOR: exclusive OR", fade(t, 0))
    v.text((W // 2, 100), "XOR compares two bits.", 22, GREY, fade(t, c[0]))
    rows = [("A", "B", "A XOR B"), ("0", "0", "0"), ("0", "1", "1"), ("1", "0", "1"), ("1", "1", "0")]
    for r, row in enumerate(rows):
        st = c[0] + .6 if r == 0 else c[r]
        for k, cell in enumerate(row):
            col = ORANGE if r == 0 else (GREEN if k == 2 else WHITE)
            g = fade(t, st) if k < 2 or r == 0 else fade(t, st + 1.0)
            v.text((300 + k * 120 + (30 if k == 2 else 0), 170 + r * 50), cell, 24 if r == 0 else 30, col, g)
        if r: v.text((720, 170 + r * 50), "same" if row[0] == row[1] else "different", 20, GREY if row[0] == row[1] else BLUE, fade(t, c[5] + (r - 1) * .3), anchor="lm")
    v.line((260, 194), (660, 194), GREY, 1, fade(t, c[0] + .6))
    v.text((W // 2, 460), "Same bits give 0.  Different bits give 1.", 30, YELLOW, fade(t, c[5] + 1.5))
    return v

# 10. Encrypt H with key Z one column at a time, then decrypt
def s10(t, c):
    v = Canvas(); v.title("Encrypting H with the key Z", fade(t, 0))
    x0 = 400; P, K, C = b8(PH), b8(PK), b8(PC)
    a = fade(t, c[0])
    v.text((x0 - 40, 140), "H", 24, GREEN, a, anchor="rm"); bits_row(v, x0, 140, P, GREEN, a)
    v.text((x0 - 40, 200), "Key Z", 24, YELLOW, a, anchor="rm"); bits_row(v, x0, 200, K, YELLOW, a)
    v.line((x0 - 25, 232), (x0 + 7 * 44 + 22, 232), GREY, 2, a)
    v.text((x0 - 40, 264), "Ciphertext", 24, BLUE, fade(t, c[1]), anchor="rm")
    bits_row(v, x0, 264, C, BLUE, 1, box_col=BLUE, each=lambda i: fade(t, c[1 + i] + .5, .3))
    for i in range(8):   # moving column highlight
        if c[1 + i] <= t < (c[2 + i] if i < 7 else c[9]):
            x = x0 + i * 44; v.box((x - 22, 112, x + 22, 292), ORANGE, fade(t, c[1 + i], .25), 3)
            same = P[i] == K[i]
            v.text((x0 + 154, 330), f"{P[i]} and {K[i]}: {'same, so 0' if same else 'different, so 1'}", 22, ORANGE, fade(t, c[1 + i], .25))
    d = fade(t, c[10])
    v.text((x0 - 40, 380), "Ciphertext", 22, BLUE, d, anchor="rm"); v.text((x0 + 154, 380), C, 26, BLUE, d, kind="m")
    v.text((x0 - 40, 420), "XOR key Z", 22, YELLOW, d, anchor="rm"); v.text((x0 + 154, 420), K, 26, YELLOW, d, kind="m")
    v.line((x0 - 25, 444), (x0 + 330, 444), GREY, 2, d)
    v.text((x0 + 154, 470), P, 26, GREEN, fade(t, c[11]), kind="m"); v.text((x0 + 330, 470), "=  H", 26, GREEN, fade(t, c[11]), anchor="lm")
    v.text((W // 2, 516), "Ciphertext 00010010 is 18: not printable, so it is shown in binary or hex.", 17, GREY, fade(t, c[11] + 3.5))
    return v

# 11. One ciphertext, four real keys
import random
_rng = random.Random(7517); CT = bytes(_rng.randrange(256) for _ in range(4))
WORDS = [("SAFE", GREEN), ("HIDE", YELLOW), ("GOLD", ORANGE), ("STAY", BLUE)]
KEYS = [bytes(x ^ ord(ch) for x, ch in zip(CT, w)) for w, _ in WORDS]
for (w, _), k in zip(WORDS, KEYS): assert bytes(x ^ y for x, y in zip(CT, k)).decode() == w   # every key really works
hx = lambda b: " ".join(f"{x:02X}" for x in b)
def s11(t, c):
    v = Canvas(); v.title("Why nobody can crack it", fade(t, 0))
    a = fade(t, c[0]); v.text((300, 120), "Ciphertext:", 22, GREY, a, anchor="rm"); v.text((320, 120), hx(CT), 30, BLUE, a, kind="m", anchor="lm")
    for i, (w, col) in enumerate(WORDS):
        g = fade(t, c[1 + i]); y = 190 + i * 58
        v.text((230, y), f"key {i + 1}:", 20, GREY, g, anchor="rm"); v.text((250, y), hx(KEYS[i]), 26, YELLOW, g, kind="m", anchor="lm")
        v.arrow((470, y), (560, y), GREY, 2, g, (t - c[1 + i]) / .5); v.text((640, y), w, 34, col, g)
    v.text((W // 2, 438), "Every key is real. With a truly random key, each message is equally likely.", 20, WHITE, fade(t, c[5]))
    v.text((W // 2, 476), "The ciphertext gives away nothing: perfect security.", 24, GREEN, fade(t, c[6]))
    return v

# 12. The four rules for the key
COND = ["The key is truly random", "The key is at least as long as the plaintext", "The key is used only once, then destroyed", "The key is kept secret"]
def s12(t, c):
    v = Canvas(); v.title("Four rules for the key", fade(t, 0))
    v.text((W // 2, 100), "Perfect security holds only if every rule is kept.", 21, GREY, fade(t, c[0]))
    for i, s_ in enumerate(COND):
        a = fade(t, c[1 + i]); y = 160 + i * 50
        v.text((170, y), f"{i + 1}.", 26, ORANGE, a, anchor="lm"); v.text((210, y), s_, 26, WHITE, a, anchor="lm")
    e = fade(t, c[5])
    v.box((150, 390, 810, 500), RED, e, 2)
    v.text((W // 2, 418), "Exam tip: write  \"the key must be used once\"", 23, WHITE, e)
    v.text((W // 2, 452), "\"It must be used once\" got no mark: \"it\" could mean the cipher.", 20, RED, e)
    v.text((W // 2, 480), "AQA examiner's report, June 2023", 16, GREY, e)
    return v

# 13. Never reuse the key
def s13(t, c):
    v = Canvas(); v.title("Never reuse the key", fade(t, 0))
    lines = [("C1 = M1 XOR K", BLUE, c[0] + 2.5), ("C2 = M2 XOR K", BLUE, c[0] + 3.5), ("C1 XOR C2 = M1 XOR K XOR M2 XOR K", WHITE, c[1]),
             ("K XOR K = 0", YELLOW, c[2]), ("C1 XOR C2 = M1 XOR M2", RED, c[3])]
    for i, (s_, col, st) in enumerate(lines): v.text((W // 2, 120 + i * 52), s_, 30, col, 1.0 if t >= st else 0, write=(t - st) / 1.0)
    v.text((W // 2, 420), "The key has vanished. Guess part of one message and the other appears.", 21, WHITE, fade(t, c[4]))
    v.text((W // 2, 456), "That is why it is called a one-time pad.", 21, GREEN, fade(t, c[4] + 3))
    return v

# 14. Computational security, the catch, and what comes next
def s14(t, c):
    v = Canvas(); v.title("Perfect versus computational security", fade(t, 0))
    a = fade(t, c[0]); b = fade(t, c[1])
    v.text((250, 120), "Every other cipher", 26, ORANGE, a); v.text((710, 120), "Vernam", 26, ORANGE, fade(t, c[2]))
    v.line((480, 100), (480, 300), GREY, 1, a)
    for i, s_ in enumerate(["computational security", "breakable in theory,", "given enough ciphertext and time", "but far too slow in practice"]):
        v.text((250, 166 + i * 32), s_, 21, YELLOW if i == 0 else WHITE, a if i == 0 else b)
    for i, s_ in enumerate(["perfect security", "secure however much", "computing power exists"]):
        v.text((710, 166 + i * 32), s_, 21, GREEN if i == 0 else WHITE, fade(t, c[2] + .3 * i))
    v.text((W // 2, 340), "The catch: a random key as long as every message, delivered in advance.", 20, WHITE, fade(t, c[3]))
    v.text((W // 2, 370), "So the Vernam cipher is rarely used.", 20, GREY, fade(t, c[3] + 3))
    v.text((W // 2, 440), "Try the lab on the prep page.", 24, GREEN, fade(t, c[4]))
    v.text((W // 2, 490), "Coming in Year 13: asymmetric encryption, which solves sharing the key.", 21, BLUE, fade(t, c[5]))
    return v

def col_say(i):
    p, k = b8(PH)[i], b8(PK)[i]; n = {"0": "nought", "1": "one"}
    if i < 2: return f"{n[p].capitalize()} and {n[k]} are the same, so nought." if p == k else f"{n[p].capitalize()} and {n[k]} are different, so one."
    return f"{n[p].capitalize()} and {n[k]}: {'same, nought' if p == k else 'different, one'}."

SCENES = {
 1: (s1, ["Encryption.", "In this video: what a cipher, plaintext and a key are,", "how the Caesar cipher works and how to break it,",
          "and the Vernam cipher, the only cipher ever proved to be perfectly secure."]),
 2: (s2, ["Four words first.", "Plaintext is the readable message.", "A cipher is the algorithm that scrambles it,", "and the key is the value the algorithm uses.",
          "What comes out is the ciphertext. Without the key, it can't be understood.", "Both ciphers here are symmetric: the same key encrypts and decrypts."]),
 3: (s3, ["The Caesar cipher shifts every letter of the message the same number of places along the alphabet. That number is the key.",
          "Take the word HELLO, with a key of three.", "Start with H, and move it along one place at a time.", "One, I.", "Two, J.", "Three, K. So H becomes K.",
          "Now the rest of the word. E moves three places to H.", "L moves three places to O, and so does the second L.", "O moves three places to R.",
          "So HELLO becomes K, H, O, O, R. To decrypt, shift every letter back three places."]),
 4: (s4, ["Letters near the end of the alphabet need care.", "Picture the alphabet as a circle, so that after Z comes A again.", "Encrypt Y with a key of four.",
          "One, Z.", "Two, A.", "Three, B.", "Four, C. So Y becomes C.",
          "AQA examiners report that this wrap round is where most Caesar marks are lost. In a program, MOD twenty six does the wrapping for you."]),
 5: (s5, ["The Caesar cipher is easy to break. There are only twenty five useful keys, so an attacker can try every one. This is a brute force attack.",
          "Here is an intercepted message.", "Key one gives nonsense.", "Key two, nonsense.", "Keys three, four, five and six, still nonsense.",
          "Key seven gives MEET AT NOON. It is the only line that makes sense.", "A computer tries all twenty five keys in a fraction of a second."]),
 6: (s6, ["The second attack is frequency analysis. In English, E is the most common letter, followed by T and A.",
          "Here is a real sentence, encrypted with a key we do not know.", "Count how many times each letter appears in the ciphertext.",
          "J is by far the most common, so J is probably E.", "J is five places after E, so the key is five.", "Shift every letter back five places, and the message appears."]),
 7: (s7, ["A substitution cipher with a randomly shuffled alphabet has about four times ten to the power twenty six keys. That is far too many to try.",
          "But each letter is still always replaced by the same letter.", "So the letter counts survive, and frequency analysis still breaks it.",
          "In the exam, this is the weakness the Caesar cipher shares with every substitution cipher. Saying it has few keys earns no mark."]),
 8: (s8, ["The Vernam cipher works in a completely different way. It works on bits, not letters.", "Every character has a binary code. In ASCII, H is seventy two.",
          "Seventy two in eight bits is nought, one, nought, nought, one, nought, nought, nought.",
          "The key is another string of bits, as long as the message. Here the key character is Z, which is ninety.",
          "Each bit of the message is combined with the matching bit of the key, using XOR."]),
 9: (s9, ["XOR stands for exclusive OR. It compares two bits.", "Nought XOR nought gives nought.", "Nought XOR one gives one.", "One XOR nought gives one.",
          "One XOR one gives nought.", "So the rule is simple. The same bits give nought, and different bits give one."]),
 10: (s10, ["Now encrypt H with the key Z, one column at a time."] + [col_say(i) for i in range(8)] +
           ["So the ciphertext is nought, nought, nought, one, nought, nought, one, nought.", "To decrypt, XOR the ciphertext with the same key.",
            "Same bits give nought, different bits give one, and H comes back. The ciphertext is eighteen, which is not a printable character, so ciphertext is usually shown in binary or hex."]),
 11: (s11, ["Here is why the Vernam cipher cannot be cracked. An attacker has intercepted this ciphertext, four characters long.",
            "With one key, it decrypts to SAFE.", "With another key, it decrypts to HIDE.", "Another gives GOLD.", "And another gives STAY.",
            "Every one of those keys is real. If the key is truly random, each message is just as likely as the others.",
            "So the ciphertext tells the attacker nothing. Trying every key just produces every possible message. This is called perfect security."]),
 12: (s12, ["Perfect security holds only if the key follows four rules.", "The key must be truly random.", "The key must be at least as long as the plaintext.",
            "The key must be used only once, then destroyed.", "And the key must be kept secret, known only to the sender and the receiver.",
            "In the exam, always write the key. In twenty twenty three, answers that said it must be used once got no mark, because it could mean the cipher."]),
 13: (s13, ["Here is why the key can never be reused. Suppose two messages are sent with the same key.", "An attacker XORs the two ciphertexts together.",
            "Any key XORed with itself gives nought.", "So the key cancels out, leaving the two messages XORed together.",
            "Guess part of one message, and the matching part of the other appears. That is why it is called a one-time pad."]),
 14: (s14, ["Every other cipher in use today has computational security instead.",
            "It could be broken in theory, given enough ciphertext and enough time, but doing so would take far too long to be useful.",
            "The Vernam cipher stays secure however much computing power exists.",
            "The catch is the key. A truly random key as long as every message has to reach the receiver safely in advance, so the Vernam cipher is rarely used.",
            "Now try the lab on the prep page.",
            "In Year 13 you will meet asymmetric encryption, which solves the problem of sharing the key."]),
}
KOKORO = None
def tts(text, path):
    global KOKORO
    if os.path.exists(path) and os.path.exists(path + ".txt") and open(path + ".txt").read() == text: return sf.info(path).duration
    if KOKORO is None:
        from kokoro_onnx import Kokoro; KOKORO = Kokoro("/home/claude/tts/kokoro-v1.0.onnx", "/home/claude/tts/voices-v1.0.bin")
    s, sr = KOKORO.create(text, voice="bm_fable", speed=1.0, lang="en-gb"); sf.write(path, s, sr); open(path + ".txt", "w").write(text)
    return len(s) / sr

GAP, LEAD, TAIL = 0.35, 0.5, 0.9
def scene_audio(n):
    segs = SCENES[n][1]; cues, chunks, t = [], [np.zeros(int(24000 * LEAD))], LEAD
    for i, s_ in enumerate(segs):
        p = f"{OUT}/parts/a{n}_{i}.wav"; d = tts(s_, p); cues.append(t)
        a, _ = sf.read(p); chunks += [a, np.zeros(int(24000 * GAP))]; t += len(a) / 24000 + GAP
    chunks.append(np.zeros(int(24000 * TAIL))); audio = np.concatenate(chunks)
    sf.write(f"{OUT}/parts/scene{n}.wav", audio, 24000); return cues, len(audio) / 24000

def render(n, still=None):
    fn = SCENES[n][0]; cues, dur = scene_audio(n)
    if still is not None:
        for k, tt in enumerate(still): v = fn(tt, cues); v.im.save(f"{OUT}/parts/still{n}_{k}.png")
        return
    frames = int(round(dur * FPS)); tmp = f"{OUT}/parts/v{n}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", f"{OUT}/parts/scene{n}.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-vf", f"fade=in:0:{FPS//2},fade=out:{frames - FPS//2}:{FPS//2}", "-c:a", "aac", "-b:a", "96k", "-ar", "24000", "-shortest", tmp], stdin=subprocess.PIPE)
    for f in range(frames): p.stdin.write(fn(f / FPS, cues).im.tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f"{OUT}/parts/v{n}.mp4"); print("scene", n, round(dur, 1), "s")
    else: raise SystemExit(f"scene {n} failed")

if __name__ == "__main__":
    if "--join" in sys.argv:
        with open(f"{OUT}/parts/list.txt", "w") as f:
            for n in sorted(SCENES): f.write(f"file 'v{n}.mp4'\n")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/parts/list.txt", "-c", "copy", "-movflags", "+faststart", f"{OUT}/a12-t2-l11.tmp.mp4"], check=True)
        os.replace(f"{OUT}/a12-t2-l11.tmp.mp4", f"{OUT}/a12-t2-l11.mp4"); print("joined")
    elif "--stills" in sys.argv:
        for n in sorted(SCENES):
            cues, dur = scene_audio(n); render(n, still=[dur - 1.2])
    else:
        for n in ([int(x) for x in sys.argv[1:]] or sorted(SCENES)): render(n)
