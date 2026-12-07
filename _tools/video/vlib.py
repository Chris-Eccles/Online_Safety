"""Shared engine for the explainer videos (the a12-t2-l11 style): dark background, Latin Modern serif, orange titles,
Kokoro bm_fable voice at 24 kHz, 960x540 at 30 fps. Each narration segment is a cue; scene functions get (t, cues).
A lesson script defines SCENES = {n: (fn, [segments])} and calls vlib.main(NAME, SCENES)."""
import sys, os, subprocess, math, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 960, 540, 30
HERE = os.path.dirname(os.path.abspath(__file__))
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
def fade(t, start, dur=0.6): return ease((t - start) / dur)
def outfade(t, end, dur=0.5): return 1 - ease((t - end) / dur)

class Canvas:
    def __init__(s): s.im = Image.new("RGB", (W, H), BG); s.d = ImageDraw.Draw(s.im)
    def text(s, xy, txt, size=28, col=WHITE, a=1.0, kind="r", anchor="mm", write=1.0):
        if a <= 0: return
        f = F(size, kind)
        if write < 1:
            bb = s.d.textbbox(xy, txt, font=f, anchor=anchor); w = bb[2] - bb[0]
            layer = Image.new("RGB", (W, H), BG); ImageDraw.Draw(layer).text(xy, txt, font=f, fill=mix(col, a), anchor=anchor)
            x1 = int(bb[0] + w * ease(write)) + 1
            if x1 > bb[0]: s.im.paste(layer.crop((bb[0] - 2, bb[1] - 4, x1, bb[3] + 4)), (bb[0] - 2, bb[1] - 4))
            return
        s.d.text(xy, txt, font=f, fill=mix(col, a), anchor=anchor)
    def width(s, txt, size, kind="r"): return s.d.textlength(txt, font=F(size, kind))
    def rel(s, x, y, name, attrs, keys=(), size=24, a=1.0, col=WHITE, hi=None, anchor="l"):
        """Exam notation Name(A, B, C) with key attributes underlined. hi = {attr: colour}. anchor 'l' (left) or 'm' (centre)."""
        if a <= 0: return
        parts = [(name + "(", col, False)]
        for i, at in enumerate(attrs):
            parts.append((at, (hi or {}).get(at, col), at in keys)); parts.append((", " if i < len(attrs) - 1 else ")", col, False))
        tw = sum(s.width(p[0], size) for p in parts); x0 = x - tw / 2 if anchor == "m" else x
        for txt, c, u in parts:
            w = s.width(txt, size); s.d.text((x0, y), txt, font=F(size), fill=mix(c, a), anchor="lm")
            if u: s.d.line([(x0, y + size * .5), (x0 + w, y + size * .5)], fill=mix(c, a), width=2)
            x0 += w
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
    def title(s, txt, a=1.0, y=46): s.text((W // 2, y), txt, 34, WHITE, a)
    def table(s, x, y, cols, rows, widths, size=19, a=1.0, rh=32, rowa=None, cellcol=None, keys=()):
        """Grid table. rowa[i] = alpha for row i; cellcol(r, c) -> colour or None; keys = header names to underline."""
        if a <= 0: return
        tw = sum(widths); xs = [x]
        for w_ in widths: xs.append(xs[-1] + w_)
        s.d.rectangle((x, y, x + tw, y + rh), fill=mix((30, 36, 46), a))
        for i, h in enumerate(cols):
            cx = xs[i] + 8; s.d.text((cx, y + rh / 2), h, font=F(size, "b"), fill=mix(ORANGE, a), anchor="lm")
            if h in keys: s.d.line([(cx, y + rh / 2 + size * .5), (cx + s.width(h, size, "b"), y + rh / 2 + size * .5)], fill=mix(ORANGE, a), width=2)
        for r, row in enumerate(rows):
            ra = a * (rowa[r] if rowa else 1)
            if ra <= 0: continue
            yy = y + rh * (r + 1)
            for i, val in enumerate(row):
                c = (cellcol(r, i) if cellcol else None) or WHITE
                s.d.text((xs[i] + 8, yy + rh / 2), str(val), font=F(size), fill=mix(c, ra), anchor="lm")
            s.d.line([(x, yy + rh), (x + tw, yy + rh)], fill=mix(GREY, ra * .5), width=1)
        s.d.rectangle((x, y, x + tw, y + rh * (len(rows) + 1)), outline=mix(GREY, a), width=1)
        for xx in xs[1:-1]: s.d.line([(xx, y), (xx, y + rh * (len(rows) + 1))], fill=mix(GREY, a * .5), width=1)
    def crow(s, p, q, col=WHITE, a=1.0, many_end=True, grow=1.0):
        """Line p→q; crow's foot at q if many_end."""
        s.line(p, q, col, 2, a, grow)
        if not many_end or a <= 0 or grow < 1: return
        ang = math.atan2(q[1] - p[1], q[0] - p[0]); bx, by = q[0] - 18 * math.cos(ang), q[1] - 18 * math.sin(ang)
        perp = ang + math.pi / 2
        for k in (-1, 0, 1): s.d.line([(bx, by), (q[0] + 12 * k * math.cos(perp), q[1] + 12 * k * math.sin(perp))], fill=mix(col, a), width=2)
    def ent(s, xy, name, col=WHITE, a=1.0, w=150, h=56):
        x, y = xy; s.box((x - w / 2, y - h / 2, x + w / 2, y + h / 2), col, a, fill=(22, 27, 35)); s.text((x, y), name, 24, col, a)

KOKORO = None
def tts(text, path):
    global KOKORO
    if os.path.exists(path) and os.path.exists(path + ".txt") and open(path + ".txt").read() == text: return sf.info(path).duration
    if KOKORO is None:
        from kokoro_onnx import Kokoro; KOKORO = Kokoro("/home/claude/tts/kokoro-v1.0.onnx", "/home/claude/tts/voices-v1.0.bin")
    a, sr = KOKORO.create(text, voice="bm_fable", speed=1.0, lang="en-gb"); sf.write(path, a, sr); open(path + ".txt", "w").write(text)
    return len(a) / sr

GAP, LEAD, TAIL = 0.35, 0.5, 0.9
def scene_audio(parts, n, segs):
    cues, chunks, t = [], [np.zeros(int(24000 * LEAD))], LEAD
    for i, s_ in enumerate(segs):
        p = f"{parts}/a{n}_{i}.wav"; tts(s_, p); cues.append(t)
        a, _ = sf.read(p); chunks += [a, np.zeros(int(24000 * GAP))]; t += len(a) / 24000 + GAP
    chunks.append(np.zeros(int(24000 * TAIL))); audio = np.concatenate(chunks)
    sf.write(f"{parts}/scene{n}.wav", audio, 24000); return cues, len(audio) / 24000

def render(parts, n, fn, segs, still=None):
    cues, dur = scene_audio(parts, n, segs)
    if still is not None:
        for k, tt in enumerate(still): fn(tt if tt >= 0 else dur + tt, cues).im.save(f"{parts}/still{n}_{k}.png")
        return
    frames = int(round(dur * FPS)); tmp = f"{parts}/v{n}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", f"{parts}/scene{n}.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-vf", f"fade=in:0:{FPS//2},fade=out:{frames - FPS//2}:{FPS//2}", "-c:a", "aac", "-b:a", "96k", "-ar", "24000", "-shortest", tmp], stdin=subprocess.PIPE)
    for f in range(frames): p.stdin.write(fn(f / FPS, cues).im.tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f"{parts}/v{n}.mp4"); print("scene", n, round(dur, 1), "s", flush=True)
    else: raise SystemExit(f"scene {n} failed")

def main(name, SCENES):
    parts = f"{HERE}/parts-{name}"; os.makedirs(parts, exist_ok=True); args = sys.argv[1:]
    if "--join" in args:
        with open(f"{parts}/list.txt", "w") as f:
            for n in sorted(SCENES): f.write(f"file 'v{n}.mp4'\n")
        out = os.path.join(os.path.dirname(os.path.dirname(HERE)), "gcse", "video", name)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{parts}/list.txt", "-c", "copy", "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
        os.replace(out + ".tmp.mp4", out + ".mp4"); print("joined", out + ".mp4")
    elif "--stills" in args:
        for n in sorted(SCENES): render(parts, n, SCENES[n][0], SCENES[n][1], still=[-1.2])
    else:
        for n in ([int(x) for x in args] or sorted(SCENES)): render(parts, n, SCENES[n][0], SCENES[n][1])
