"""Explainer video: Encryption, Caesar and Vernam (AQA 7517 4.5.6.10), in the Env Sci video style
(dark background, Latin Modern serif, orange titles, Kokoro bm_fable voice at 24 kHz, 960x540 at 30 fps).
python3 make.py [scene numbers...]   then   python3 make.py --join
Each scene: narration segments -> one wav per segment; draw(t, cues) -> frames piped to ffmpeg."""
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
def caesar(t, n): return "".join(A[(A.index(c) + n) % 26] if c in A else c for c in t)
b8 = lambda x: format(x, "08b")

def s1(t, c):
    v = Canvas()
    v.text((W // 2, 150), "Encryption", 54, ORANGE, write=(t - 0.2) / 1.6)
    v.line((300, 192), (660, 192), ORANGE, 2, 1, (t - 1.2) / 1.0)
    v.text((W // 2, 232), "Caesar and Vernam ciphers", 26, GREY, fade(t, 1.6))
    items = ["1.  Plaintext, ciphertext, cipher and key", "2.  The Caesar cipher and how to break it", "3.  The Vernam cipher and perfect security"]
    for i, it in enumerate(items): v.text((300, 300 + i * 40), it, 25, WHITE, fade(t, c[1] + i * 1.2), anchor="lm")
    v.text((W // 2, 500), "AQA A Level Computer Science · 4.5.6.10", 18, GREY, fade(t, 1.6) * 0.8)
    return v

def s2(t, c):
    v = Canvas(); v.title("Four words to know", fade(t, 0))
    # plaintext -> cipher (+key) -> ciphertext
    a1, a2, a3 = fade(t, c[0] + .3), fade(t, c[1]), fade(t, c[2])
    v.box((60, 200, 260, 280), GREEN, a1); v.text((160, 226), "Plaintext", 24, GREEN, a1); v.text((160, 258), "ATTACK AT DAWN", 18, WHITE, a1, "m")
    v.arrow((270, 240), (370, 240), GREY, 2, a2, (t - c[1]) / .8)
    v.box((380, 200, 580, 280), ORANGE, a2); v.text((480, 226), "Cipher", 24, ORANGE, a2); v.text((480, 258), "the algorithm", 18, GREY, a2)
    v.box((420, 330, 540, 380), YELLOW, a3); v.text((480, 355), "Key", 24, YELLOW, a3); v.arrow((480, 328), (480, 288), YELLOW, 2, a3, (t - c[2]) / .8)
    a4 = fade(t, c[3])
    v.arrow((590, 240), (690, 240), GREY, 2, a4, (t - c[3]) / .8)
    v.box((700, 200, 900, 280), BLUE, a4); v.text((800, 226), "Ciphertext", 24, BLUE, a4); v.text((800, 258), "DWWDFN DW GDZQ", 18, WHITE, a4, "m")
    a5 = fade(t, c[4])
    v.text((W // 2, 440), "Symmetric: the same key encrypts and decrypts", 26, WHITE, a5)
    v.text((W // 2, 476), "Caesar and Vernam are both symmetric ciphers", 20, GREY, a5)
    return v

def s3(t, c):
    v = Canvas(); v.title("The Caesar cipher", fade(t, 0))
    v.text((W // 2, 96), "Shift every letter the same number of places. The shift is the key.", 21, GREY, fade(t, c[0] + .5))
    x0, cw = 63, 32.6
    shift = 3 * ease((t - c[1]) / 2.0)
    for i, ch in enumerate(A):
        x = x0 + i * cw
        v.text((x, 160), ch, 24, WHITE, fade(t, c[0] + .3 + i * .02))
        v.text((x, 214), A[(i + int(round(shift))) % 26], 24, ORANGE, fade(t, c[1]))
        if fade(t, c[1]) > 0: v.line((x, 176), (x, 196), GREY, 1, .5 * fade(t, c[1]))
    v.text((30, 160), "P", 16, GREY, fade(t, c[1]), anchor="lm"); v.text((30, 214), "C", 16, GREY, fade(t, c[1]), anchor="lm")
    v.text((W // 2, 252), "Key = 3", 22, YELLOW, fade(t, c[1] + 1.5))
    # ZEBRA -> CHEUD
    a = fade(t, c[2]); word, enc = "ZEBRA", "CHEUD"
    for i, (p, q) in enumerate(zip(word, enc)):
        x = 330 + i * 75; k = fade(t, c[2] + .5 + i * .5)
        v.text((x, 320), p, 40, GREEN, a); v.arrow((x, 344), (x, 390), GREY, 2, k, (t - c[2] - .5 - i * .5) / .5); v.text((x, 418), q, 40, BLUE, k)
    wa = fade(t, c[3])
    v.box((300, 290, 364, 446), RED, wa, 3)
    v.text((W // 2, 480), "Z wraps round to the start: X, Y, Z, then A, B, C", 22, RED, wa)
    v.text((W // 2, 512), "AQA examiners: most Caesar slips are on the letter that wraps round", 18, GREY, fade(t, c[4]))
    return v

FREQ = [("E", 12.7), ("T", 9.1), ("A", 8.2), ("O", 7.5), ("I", 7.0), ("N", 6.7), ("S", 6.3), ("H", 6.1), ("R", 6.0)]
def s4(t, c):
    v = Canvas(); v.title("Breaking the Caesar cipher", fade(t, 0))
    # left: brute force list
    a = fade(t, c[0]); cip = "TLLA HA UVVU"
    v.text((240, 100), "1.  Brute force: try all 25 keys", 22, ORANGE, a)
    v.text((240, 132), cip, 22, BLUE, a, "m")
    for k in range(1, 10):
        g = fade(t, c[0] + 1.0 + k * .45, .3)
        v.text((140, 160 + (k - 1) * 30), f"{k:>2}:  {caesar(cip, -k)}", 20, GREEN if k == 7 else GREY, g, "m", anchor="lm")
    v.text((140, 160 + 9 * 30), "…  up to 25: a computer tries them all instantly", 17, GREY, fade(t, c[0] + 5.6), anchor="lm")
    hl = fade(t, c[1])
    v.box((128, 160 + 6 * 30 - 15, 360, 160 + 6 * 30 + 15), GREEN, hl, 2)
    v.text((240, 470), "Key 7: MEET AT NOON", 22, GREEN, hl)
    # right: frequency analysis
    b = fade(t, c[2]); v.text((710, 100), "2.  Frequency analysis", 22, ORANGE, b)
    base, bw = 520, 40
    for i, (ch, f) in enumerate(FREQ):
        g = ease((t - c[2] - .4 - i * .12) / .6); h = f * 14 * g; x = 545 + i * bw
        if g > 0: v.d.rectangle((x, 400 - h, x + 28, 400), fill=mix(BLUE if i else ORANGE, b))
        v.text((x + 14, 416), ch, 18, WHITE, b)
    v.text((710, 446), "Letter frequencies in English", 17, GREY, b)
    s = fade(t, c[3])
    v.text((710, 140), "Each letter always becomes the same letter,", 18, WHITE, s)
    v.text((710, 164), "so the most common ciphertext letter is", 18, WHITE, s)
    v.text((710, 188), "probably E.", 18, WHITE, s)
    e = fade(t, c[4])
    v.text((W // 2, 500), "This weakness is shared by every simple substitution cipher, however many keys it has.", 18, YELLOW, e)
    return v

def s5(t, c):
    v = Canvas(); v.title("The Vernam cipher: XOR every bit", fade(t, 0))
    a = fade(t, c[0])
    rows = [("A", "B", "A XOR B"), ("0", "0", "0"), ("0", "1", "1"), ("1", "0", "1"), ("1", "1", "0")]
    for r, row in enumerate(rows):
        for k, cell in enumerate(row):
            col = ORANGE if r == 0 else (GREEN if k == 2 else WHITE)
            v.text((90 + k * 70 + (25 if k == 2 else 0), 130 + r * 36), cell, 22 if r == 0 else 24, col, a * fade(t, c[0] + r * .25))
    v.line((60, 148), (300, 148), GREY, 1, a)
    v.text((185, 330), "same bits give 0", 19, GREY, fade(t, c[1])); v.text((185, 356), "different bits give 1", 19, GREY, fade(t, c[1]))
    # worked example
    P, K = ord("H"), ord("Z"); C = P ^ K
    lab = [("H  (72)", b8(P), GREEN), ("Key Z  (90)", b8(K), YELLOW), ("Ciphertext", b8(C), BLUE)]
    x0 = 560
    for r, (name, bits, col) in enumerate(lab):
        y = 150 + r * 62; ar = fade(t, c[2] + r * .6) if r < 2 else 1.0
        if r < 2: v.text((x0 - 28, y), name, 20, col, ar, anchor="rm")
        else: v.text((x0 - 28, y), name, 20, col, fade(t, c[3]), anchor="rm")
        for i, bt in enumerate(bits):
            x = x0 + i * 44
            if r < 2: v.box((x - 18, y - 22, x + 18, y + 22), GREY, ar * .6, 1); v.text((x, y), bt, 26, WHITE, ar, "m")
            else:
                g = fade(t, c[3] + .3 + i * .35, .3)
                v.box((x - 18, y - 22, x + 18, y + 22), BLUE, g * .7, 1); v.text((x, y), bt, 26, BLUE, g, "m")
    v.line((x0 - 25, 150 + 62 * 2 - 33), (x0 + 7 * 44 + 22, 150 + 62 * 2 - 33), GREY, 2, fade(t, c[3]))
    d = fade(t, c[4])
    v.text((710, 380), "Decrypt: ciphertext XOR the same key", 21, WHITE, d)
    v.text((710, 412), f"{b8(C)}  XOR  {b8(K)}  =  {b8(P)}  =  H", 18, GREEN, d, "m")
    v.text((W // 2, 490), "Ciphertext is usually shown in binary or hex: 18 is not a printable character.", 18, GREY, fade(t, c[5]))
    return v

COND = ["The key is truly random", "The key is at least as long as the plaintext", "The key is used only once, then destroyed", "The key is kept secret"]
def s6(t, c):
    v = Canvas(); v.title("Perfect security", fade(t, 0))
    v.text((W // 2, 100), "The Vernam cipher is unbreakable only if four conditions hold.", 21, GREY, fade(t, c[0] + .3))
    for i, s_ in enumerate(COND):
        a = fade(t, c[1] + i * 1.4) if i < 2 else fade(t, c[2] + (i - 2) * 1.4)
        v.text((170, 160 + i * 50), f"{i + 1}.", 26, ORANGE, a, anchor="lm"); v.text((210, 160 + i * 50), s_, 26, WHITE, a, anchor="lm")
    e = fade(t, c[3])
    v.box((150, 390, 810, 500), RED, e, 2)
    v.text((W // 2, 418), "Exam tip: write  \"the key must be used once\"", 23, WHITE, e)
    v.text((W // 2, 452), "\"It must be used once\" got no mark: \"it\" could mean the cipher.", 20, RED, e)
    v.text((W // 2, 480), "AQA examiner's report, June 2023", 16, GREY, e)
    return v

GUESSES = [("SAFE", GREEN), ("HIDE", YELLOW), ("GOLD", ORANGE), ("STAY", BLUE)]
def s7(t, c):
    v = Canvas(); v.title("Why nobody can crack it", fade(t, 0))
    a = fade(t, c[0])
    v.box((60, 210, 250, 280), BLUE, a); v.text((155, 234), "Ciphertext", 20, BLUE, a); v.text((155, 260), "4 characters", 18, GREY, a)
    for i, (w, col) in enumerate(GUESSES):
        g = fade(t, c[1] + i * .7); y = 130 + i * 75
        v.arrow((260, 245), (520, y), GREY, 2, g, (t - c[1] - i * .7) / .6)
        v.text((390, (245 + y) / 2 - 14), f"key {i + 1}", 16, GREY, g)
        v.text((600, y), w, 34, col, g)
    q = fade(t, c[2])
    v.text((790, 230), "Every key is equally likely,", 19, WHITE, q); v.text((790, 256), "so every message is", 19, WHITE, q); v.text((790, 282), "equally likely.", 19, WHITE, q)
    v.text((790, 330), "The ciphertext gives", 19, GREEN, fade(t, c[3])); v.text((790, 356), "away nothing.", 19, GREEN, fade(t, c[3]))
    r = fade(t, c[4])
    v.d.rectangle((0, 420, W, H), fill=mix(BG, 1))
    v.text((W // 2, 448), "Every other cipher has computational security:", 22, ORANGE, r)
    v.text((W // 2, 480), "breakable in theory, given enough time and ciphertext, but far too slow in practice.", 19, WHITE, r)
    return v

def s8(t, c):
    v = Canvas(); v.title("Never reuse the key", fade(t, 0))
    lines = [("C1 = M1 XOR K", BLUE, c[0]), ("C2 = M2 XOR K", BLUE, c[0] + .8), ("C1 XOR C2 = M1 XOR K XOR M2 XOR K", WHITE, c[1]), ("K XOR K = 0", YELLOW, c[2]), ("C1 XOR C2 = M1 XOR M2", RED, c[3])]
    for i, (s_, col, st) in enumerate(lines): v.text((W // 2, 120 + i * 52), s_, 30, col, fade(t, st), kind="r", write=(t - st) / 1.0)
    v.text((W // 2, 420), "The key has vanished. Guess part of one message and the other appears.", 21, WHITE, fade(t, c[4]))
    v.text((W // 2, 456), "That is why it is called a one-time pad.", 21, GREEN, fade(t, c[4] + 1))
    return v

def s9(t, c):
    v = Canvas(); v.title("Summary", fade(t, 0))
    left = ["Caesar cipher", "shift every letter by the key", "only 25 keys: brute force", "same letter, same letter:", "frequency analysis"]
    right = ["Vernam cipher", "XOR each bit with the key", "truly random, as long as the", "message, used once, kept secret", "perfect security"]
    for i, s_ in enumerate(left): v.text((250, 120 + i * 40), s_, 28 if i == 0 else 22, ORANGE if i == 0 else WHITE, fade(t, c[0] + i * .4))
    for i, s_ in enumerate(right): v.text((710, 120 + i * 40), s_, 28 if i == 0 else 22, ORANGE if i == 0 else WHITE, fade(t, c[1] + i * .4))
    v.line((480, 100), (480, 330), GREY, 1, fade(t, c[0]))
    v.text((W // 2, 400), "Both are symmetric. Every other cipher relies on computational security.", 21, GREY, fade(t, c[2]))
    v.text((W // 2, 460), "Now try the lab: encrypt, crack, and XOR for yourself.", 25, GREEN, fade(t, c[3]))
    return v

SCENES = {
 1: (s1, ["Encryption.",
          "In this video: the four key words, the Caesar cipher and how to break it, and the Vernam cipher, the only cipher ever proved to be perfectly secure."]),
 2: (s2, ["Four words first.",
          "Plaintext is the readable message.",
          "A cipher is the algorithm that scrambles it, and the key is the value the algorithm uses.",
          "What comes out is the ciphertext. Without the key, it can't be understood.",
          "Both ciphers in this video are symmetric: the same key encrypts and decrypts."]),
 3: (s3, ["The Caesar cipher shifts every letter of the alphabet by the same amount.",
          "With a key of three, A becomes D, B becomes E, and so on.",
          "So ZEBRA becomes C, H, E, U, D.",
          "Look at the Z. There is nothing after Z, so it wraps round to the start: Z moves three places to C.",
          "Examiners report that this wrap round is where most marks are lost."]),
 4: (s4, ["The Caesar cipher is easy to break, in two ways. First, there are only twenty five useful keys, so a computer can simply try every one. This is a brute force attack.",
          "Only one line makes sense: key seven gives MEET AT NOON.",
          "Second, frequency analysis.",
          "Every E in the plaintext becomes the same ciphertext letter, so the most common letter in the ciphertext is probably E.",
          "That second weakness matters most. A substitution cipher with a random alphabet has far too many keys to try, but frequency analysis still breaks it."]),
 5: (s5, ["The Vernam cipher works on bits. It combines each bit of the message with a bit of the key using XOR.",
          "XOR gives nought when the bits are the same, and one when they are different.",
          "Here is the letter H, seventy two in ASCII, and the key letter Z, ninety.",
          "XOR each column in turn, and the ciphertext is nought, nought, nought, one, nought, nought, one, nought.",
          "To decrypt, XOR the ciphertext with the same key, and the H comes back.",
          "The result is eighteen, which is not a printable character, so ciphertext is usually written in binary or hex."]),
 6: (s6, ["The Vernam cipher has perfect security, but only when the key follows four rules.",
          "The key must be truly random, and at least as long as the plaintext.",
          "It must be used only once and then destroyed, and it must be kept secret.",
          "In the exam, always write the key. In twenty twenty three, students who wrote it must be used once got no mark, because it could mean the cipher."]),
 7: (s7, ["So why can't it be cracked? Take a ciphertext four characters long.",
          "With one key it decrypts to SAFE. With another, HIDE. Another gives GOLD, another STAY.",
          "A truly random key makes every one of these equally likely.",
          "So the ciphertext gives the attacker no information at all. Trying every key just produces every possible message.",
          "Every other cipher relies on computational security. It could be broken in theory, given enough time and ciphertext, but doing so would take far too long."]),
 8: (s8, ["One last rule shows why the key is used only once. Suppose two messages are sent with the same key.",
          "An attacker who XORs the two ciphertexts together gets this.",
          "But any key XORed with itself is zero.",
          "So the key cancels out, leaving the two messages XORed together.",
          "Guess part of one message, and the matching part of the other appears. That is why it is called a one-time pad."]),
 9: (s9, ["To sum up. The Caesar cipher shifts every letter by the key, and falls to brute force and to frequency analysis.",
          "The Vernam cipher XORs every bit with a truly random key, as long as the message, used once and kept secret, and that gives perfect security.",
          "Every other cipher relies on computational security.",
          "Now try the lab on the prep page."]),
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
