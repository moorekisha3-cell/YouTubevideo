"""Shot DSL, narration timing, audio mix and frame renderer."""
import hashlib, json, math, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import skia
from .draw import D, W, H, INK, ease, pop
from .props import PROPS
from .bgs import BGS

FPS, SR = 24, 24000
CACHE = os.environ.get("POV_CACHE", os.path.expanduser("~/.cache/pov_series"))


class E:
    """One thing on screen. `at`/`out`: seconds, negative seconds (from the end) or a phrase of the narration."""
    def __init__(self, kind, x, y, s=1.0, at=0, out=None, anim=None, rot=0, flip=False, move=None, acts=(), talk=None, sfx=None, **kw):
        self.kind, self.x, self.y, self.s, self.at, self.out, self.rot, self.flip = kind, x, y, s, at, out, rot, flip
        self.anim = anim or ("none" if at == 0 else "pop")
        self.move, self.acts, self.talk, self.sfx, self.kw = move, acts, talk, sfx, kw


class Shot:
    def __init__(self, bg, text, els=(), cam="in", hud=None, pad=.25, dur=None, level=None, sfx=(), min=0):
        self.bg = bg if isinstance(bg, tuple) else (bg, {})
        self.text, self.els, self.cam, self.hud, self.pad, self.fixed, self.level, self.sfx, self.min = text, list(els), cam, hud, pad, dur, level, sfx, min

    def cue(self, q):
        if isinstance(q, (int, float)): return self.dur + q if q < 0 else q
        i = self.text.find(q)
        if i < 0: raise ValueError(f"cue {q!r} not in narration: {self.text[:60]!r}")
        for a, b, t0, t1 in self.sents:
            if a <= i <= b: return t0 + (t1 - t0) * (i - a) / max(1, b - a)
        return self.sents[-1][3]


def Level(n, title, spoken=None, bg="#e5453a", art=None):
    return Shot(("flat", dict(c=bg, rays=True)), spoken or f"Level {n}. {title}.", [art] if art else [], cam="none", level=(n, title), pad=.35)


# ───────────── narration
def split_sentences(txt):
    out = []
    for m in re.finditer(r"[^.!?]+(?:[.!?]+['\"]?|$)\s*", txt):
        if m.group().strip(): out.append((m.start(), m.end(), m.group().strip()))
    return out


_k = None
def tts(text, voice, speed):
    import soundfile as sf
    os.makedirs(CACHE + "/tts", exist_ok=True)
    fn = f"{CACHE}/tts/{hashlib.md5(f'{voice}|{speed}|{text}'.encode()).hexdigest()}.wav"
    if not os.path.exists(fn):
        global _k
        if _k is None:
            from kokoro_onnx import Kokoro
            m = os.environ.get("KOKORO_DIR", CACHE + "/models"); _k = Kokoro(m + "/kokoro-v1.0.onnx", m + "/voices-v1.0.bin")
        a, r = _k.create(text, voice=voice, speed=speed); assert r == SR
        n = np.where(np.abs(a) > .012)[0]; a = a[max(0, n[0] - 500):n[-1] + 1400]
        a[-600:] *= np.linspace(1, 0, 600); sf.write(fn, a, SR)
    return sf.read(fn, dtype="float32")[0]


def layout(shots, voice="am_michael", speed=1.08, gap=.2):
    t = 0; clips = []; subs = []
    for sh in shots:
        lead = .45 if sh.level else .12; c = lead; sh.sents = []
        for a, b, s in split_sentences(sh.text or ""):
            w = tts(s, voice, speed); d = len(w) / SR
            sh.sents.append((a, b, c, c + d)); clips.append((t + c, w)); subs.append((t + c, t + c + d, s)); c += d + gap
        sh.dur = round(max(sh.fixed or 0, sh.min, (c - gap if sh.sents else 0) + sh.pad) * FPS) / FPS; sh.t0 = t; t += sh.dur
        for e in sh.els:
            e.t0 = sh.cue(e.at); e.t1 = sh.cue(e.out) if e.out is not None else 1e9
            e.mv = [(sh.cue(m[0]), m[1], m[2], m[3] if len(m) > 3 else 1.0) for m in ([e.move] if isinstance(e.move, tuple) else e.move or [])]
            e.ac = [(sh.cue(a[0]), a[1], a[2]) for a in e.acts]
            tk = e.talk
            e.tk = [(0, 1e9)] if tk is True else [] if not tk else [(sh.cue(p), sh.cue(q)) for p, q in ([tk] if isinstance(tk, tuple) else tk)]
        sh.hudv = None if sh.hud == "off" else sh.hud
    return t, clips, subs


# ───────────── sound design (all synthesised)
def _n(d): return np.arange(int(d * SR)) / SR
def sfx(name):
    rng = np.random.default_rng(1)
    if name == "pop": t = _n(.09); return .32 * np.sin(2 * np.pi * (420 * t + 2600 * t * t)) * np.exp(-t * 38)
    if name == "whoosh":
        t = _n(.42); x = rng.standard_normal(len(t)); x = np.convolve(x, np.ones(9) / 9, "same"); return .5 * x * np.sin(np.pi * t / .42) ** 2
    if name == "ding": t = _n(1.1); return .2 * (np.sin(2 * np.pi * 1318 * t) + .5 * np.sin(2 * np.pi * 2637 * t)) * np.exp(-t * 4.5)
    if name == "cash":
        a = sfx("ding"); b = np.roll(a, int(.09 * SR)) * 1.1; b[:int(.09 * SR)] = 0; t = _n(.05); a = a + b; a[:len(t)] += .3 * rng.standard_normal(len(t)) * np.exp(-t * 60); return a
    if name == "thud": t = _n(.4); return .85 * np.sin(2 * np.pi * (95 * t - 70 * t * t)) * np.exp(-t * 11)
    if name == "ring":
        t = _n(1.0); return .16 * np.sign(np.sin(2 * np.pi * 22 * t)) * (np.sin(2 * np.pi * 950 * t) + np.sin(2 * np.pi * 1180 * t)) * np.minimum(1, (1 - t) * 12)
    if name == "buzz": t = _n(.5); return .22 * np.tanh(3 * np.sin(2 * np.pi * 150 * t)) * ((t % .25) < .17)
    if name == "sad":
        o = []
        for f, d in ((392, .28), (370, .28), (349, .28), (329, .8)):
            t = _n(d); ph = 2 * np.pi * (f * t) + (3 * np.sin(2 * np.pi * 6 * t) if d > .5 else 0); o.append(.17 * np.tanh(2.2 * np.sin(ph)) * np.minimum(1, t * 40) * np.exp(-t * 1.6))
        return np.concatenate(o)
    if name == "splash": t = _n(.9); x = rng.standard_normal(len(t)); return .35 * np.convolve(x, np.ones(5) / 5, "same") * np.exp(-t * 5) * np.minimum(1, t * 50)
    if name == "win":
        o = np.zeros(int(1.3 * SR))
        for i, f in enumerate((523, 659, 784, 1047, 1319, 1568)): t = _n(.5); k = int(i * .085 * SR); o[k:k + len(t)] += .13 * np.sin(2 * np.pi * f * t) * np.exp(-t * 7)
        return o
    raise KeyError(name)


CHORDS = {  # midi roots + type, one bar each
    "lofi": (84, [(57, "m7"), (62, "m7"), (55, "7"), (60, "M7")]),
    "swing": (112, [(62, "m7"), (55, "7"), (60, "M7"), (57, "7")]),
    "classy": (96, [(65, "M7"), (64, "m7"), (62, "m7"), (60, "7")]),
}
def music(dur, style):
    bpm, prog = CHORDS[style]; beat = 60 / bpm; out = np.zeros(int((dur + 3) * SR), np.float32); rng = np.random.default_rng(7)
    iv = {"m7": (0, 3, 7, 10), "7": (0, 4, 7, 10), "M7": (0, 4, 7, 11)}
    def add(t0, x):
        i = int(t0 * SR)
        if i < len(out): x = x[:len(out) - i]; out[i:i + len(x)] += x
    def note(m, d, v, soft=True):
        t = _n(d); f = 440 * 2 ** ((m - 69) / 12); x = np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 5) + .12 * np.sin(6 * np.pi * f * t) * np.exp(-t * 9)
        return v * x * np.exp(-t * (2.2 if soft else 5)) * np.minimum(1, t * 220) * np.minimum(1, (d - t) * 30)
    kt = _n(.22); kick = .5 * np.sin(2 * np.pi * (48 * kt + 9 * (1 - np.exp(-kt * 32)))) * np.exp(-kt * 15)
    ht = _n(.05); hat = .05 * np.diff(rng.standard_normal(len(ht) + 1)) * np.exp(-ht * 85)
    st = _n(.16); sn = .11 * rng.standard_normal(len(st)) * np.exp(-st * 27)
    for b in range(int(dur / (4 * beat)) + 1):
        r, q = prog[b % 4]; t0 = b * 4 * beat; n = [r + i for i in iv[q]]
        for j in ((0, 1.5, 3) if style == "lofi" else (.67, 2, 3.67) if style == "swing" else (0, 2)):
            for m in n: add(t0 + j * beat, note(m, 1.5 * beat, .055))
        bs = (0, 2, 4, 5) if style == "swing" else (0, 0, 4, 2) if style == "lofi" else (0, 4, 2, 4)
        for j in range(4):
            if style == "swing" or j % 2 == 0: add(t0 + j * beat, note(r - 24 + (0, 0, iv[q][1], 0, 7, 9)[bs[j]] + 12 * 0, beat * .95, .2, False))
        for j in range(8):
            sw = (j // 2 + (.64 if j % 2 else 0)) * beat; add(t0 + sw, hat)
        for j in (0, 2): add(t0 + j * beat, kick)
        for j in (1, 3): add(t0 + j * beat, sn)
        if b % 8 > 1:
            for j in rng.choice(8, 3, replace=False): add(t0 + j * beat / 2, note(int(rng.choice(n)) + 12 * int(rng.integers(1, 3)), beat, .05, False))
    return out


def mix(shots, dur, clips, style, path):
    import soundfile as sf
    N = int((dur + .5) * SR); v = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
    for t, w in clips: i = int(t * SR); v[i:i + len(w)] += w[:N - i]
    def add(t, nm, g=1.0):
        x = sfx(nm).astype(np.float32) * g; i = int(t * SR); x = x[:max(0, N - i)]; fx[i:i + len(x)] += x
    for sh in shots:
        if sh.level: add(sh.t0, "whoosh", .8); add(sh.t0 + .22, "thud", .7)
        for e in sh.els:
            if e.sfx: add(sh.t0 + e.t0, e.sfx)
            elif e.at != 0 and e.anim == "pop": add(sh.t0 + e.t0, "pop", .6)
        for c, nm in sh.sfx: add(sh.t0 + sh.cue(c), nm)
    m = music(dur, style)[:N]
    env = np.abs(v); k = int(.25 * SR); env = np.convolve(env, np.ones(k) / k, "same"); duck = 1 - .5 * np.clip(env / .05, 0, 1)
    m = m * duck * np.minimum(1, (N - np.arange(N)) / (2.5 * SR))
    v = v / (np.abs(v).max() + 1e-6) * .85
    x = v + .5 * fx + .30 * m
    sf.write(path, np.tanh(x * 1.05) * .95, SR)


# ───────────── picture
def _persp(e, t):
    x, y = e.x, e.y; moving = False
    for t0, nx, ny, d in e.mv:
        if t >= t0: k = (t - t0) / d; q = ease(k); x, y = x + (nx - x) * q, y + (ny - y) * q; moving = k < 1
    return x, y, moving


def draw_el(d, e, t):
    if t < e.t0 or t >= e.t1: return
    lt = t - e.t0; x, y, mv = _persp(e, t); s = e.s; rot = e.rot; kw = dict(e.kw)
    k = min(1, lt / .32)
    if e.anim == "pop": s *= max(.001, pop(k))
    elif e.anim == "drop": y -= (1 - ease(min(1, lt / .28))) * 900
    elif e.anim == "left": x -= (1 - ease(min(1, lt / .45))) * 1300
    elif e.anim == "right": x += (1 - ease(min(1, lt / .45))) * 1300
    elif e.anim == "up": y += (1 - ease(min(1, lt / .45))) * 900
    elif e.anim == "slam": s *= 1 + 2.2 * (1 - ease(min(1, lt / .16)))
    if e.kind == "person":
        prev = kw.get("pose", "stand"); kw["pose_from"] = prev; kw["k"] = 1
        for a0, ps, fc in e.ac:
            if t >= a0:
                kw["pose_from"] = kw["pose"] if "pose" in kw else "stand"; kw["pose"] = ps or kw.get("pose", "stand"); kw["k"] = (t - a0) / .22
                if fc: kw["face"] = fc
        if mv and kw.get("pose", "stand") in ("stand", "hold", "phone", "read", "sad", "wave"): kw["walk"] = True
        if e.tk: kw["talk"] = lambda _t: any(a <= t < b for a, b in e.tk)
        kw["clock"] = t; kw["mirrored"] = e.flip
    with d.at(x, y, s, rot, sx=-s if e.flip else None): PROPS[e.kind](d, lt, **kw)


def fmt(v): return ("-" if v < 0 else "") + "$" + f"{abs(int(round(v))):,}"


def render_frame(d, shots, idx, t, meta):
    """idx: shot index, t: shot-local time"""
    sh = shots[idx]; d.t = t; d.seed = int((sh.t0 + t) * 5) + 1; cv = d.cv
    cv.save()
    p = t / max(.01, sh.dur); z = 1.0; dx = dy = 0
    if sh.cam == "in": z = 1.0 + .07 * p
    elif sh.cam == "out": z = 1.09 - .08 * p
    elif sh.cam == "left": z = 1.08; dx = 60 - 120 * p
    elif sh.cam == "right": z = 1.08; dx = -60 + 120 * p
    elif sh.cam == "push": z = 1.0 + .28 * ease(p)
    elif sh.cam == "shake": z = 1.05; dx = math.sin(t * 47) * 9; dy = math.cos(t * 39) * 9
    if t < .14 and not sh.level: z *= 1 + .035 * (1 - t / .14)
    cv.translate(W / 2 + dx, H / 2 + dy); cv.scale(z, z); cv.translate(-W / 2, -H / 2)
    BGS[sh.bg[0]](d, t, **sh.bg[1])
    for e in sh.els: draw_el(d, e, t)
    cv.restore()
    if sh.level:
        n, title = sh.level; tag = f"{meta.get('chapter', 'LEVEL')} {n}"; k = pop(min(1, t / .35)); k2 = pop(min(1, max(0, t - .2) / .35)); up = -190 if len(sh.els) else -60
        with d.at(W / 2, H / 2 + up - 120, max(.001, k), rot=-4): d.r(-(d.tw(tag, 96) / 2 + 45), -70, d.tw(tag, 96) + 90, 140, INK, 24, 0); d.text(tag, 0, 0, 96, "#ffd23f")
        with d.at(W / 2, H / 2 + up + 60, max(.001, k2)): d.text(title.upper(), 0, 0, 150, "#ffffff", out=INK, ow=30, maxw=1500)
    # money counter
    prev = next((s.hudv for s in reversed(shots[:idx]) if s.hudv is not None), None); cur = sh.hudv if sh.hudv is not None else prev
    if cur is not None and not sh.level and sh.hud != "off":
        a = prev if prev is not None else cur; q = ease(min(1, max(0, t - .3) / 1.0)); v = a + (cur - a) * q
        if abs(cur - a) < .5: v = cur
        c = "#ffffff" if q >= 1 or cur == a else "#5fd06f" if (cur > a) != bool(meta.get("count")) else "#ff5a4f"
        txt = f"{int(round(v)):,}" if meta.get("count") else fmt(v); w = max(300, d.tw(txt, 66) + 70, d.tw(meta["hud"], 30) + 66)
        d.r(40, 36, w, 128, INK, 24, 0); d.text(meta["hud"], 72, 68, 30, "#ffd23f", align="l"); d.text(txt, 72, 118, 66, c, align="l")
    if t < .12 and idx and sh.level: cv.drawRect(skia.Rect.MakeWH(W, H), d.fillp("#ffffff", (1 - t / .12) * .8, wob=False))


def _chunk(a):
    mod, f0, f1, out, scale = a
    from importlib import import_module
    v = import_module(mod); layout(v.SHOTS, v.VOICE, v.SPEED)
    surf = skia.Surface(int(W * scale), int(H * scale)); cv = surf.getCanvas(); cv.scale(scale, scale); d = D(cv); starts = [round(s.t0 * FPS) for s in v.SHOTS]
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{int(W*scale)}x{int(H*scale)}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", "21", "-threads", "2", "-pix_fmt", "yuv420p", "-video_track_timescale", "24000", out], stdin=subprocess.PIPE)
    import bisect
    for f in range(f0, f1):
        i = bisect.bisect_right(starts, f) - 1; cv.clear(0xFFFFFFFF); render_frame(d, v.SHOTS, i, (f - starts[i]) / FPS, v.META); pr.stdin.write(surf.toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
    return out


def ts(t, sep=","): return f"{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d}{sep}{int(t%1*1000):03d}"


def build(mod, outdir, jobs=4):
    from importlib import import_module
    v = import_module(mod); os.makedirs(outdir, exist_ok=True); name = v.META["slug"]
    dur, clips, subs = layout(v.SHOTS, v.VOICE, v.SPEED); wav = f"{outdir}/{name}.wav"; mix(v.SHOTS, dur, clips, v.META["music"], wav)
    with open(f"{outdir}/{name}.srt", "w") as f:
        for i, (a, b, s) in enumerate(subs): f.write(f"{i+1}\n{ts(a)} --> {ts(b)}\n{s}\n\n")
    n = round(dur * FPS); step = 24 * 20; parts = [(mod, a, min(n, a + step), f"{outdir}/_{name}_{a:06d}.mp4", 1.0) for a in range(0, n, step)]
    with ProcessPoolExecutor(jobs) as ex: files = list(ex.map(_chunk, parts))
    open(f"{outdir}/_{name}.txt", "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in files))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{outdir}/_{name}.txt", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{outdir}/{name}.mp4"])
    for x in files + [f"{outdir}/_{name}.txt", wav]: os.remove(x)
    return f"{outdir}/{name}.mp4", dur


def chapters(v):
    out = ["0:00 Intro"]
    for s in v.SHOTS:
        if s.level: out.append(f"{int(s.t0//60)}:{int(s.t0%60):02d} {v.META.get('chapter', 'LEVEL').capitalize()} {s.level[0]}: {s.level[1]}")
    return out


def sheet(mod, out, per=2, cols=5, only=None):
    """contact sheet for review"""
    from importlib import import_module
    v = import_module(mod); layout(v.SHOTS, v.VOICE, v.SPEED); idx = only or range(len(v.SHOTS)); cells = [(i, q) for i in idx for q in ([.5, .97] if per == 2 else [.9])]
    tw, th = 480, 270; rows = -(-len(cells) // cols); S = skia.Surface(cols * tw, rows * th); c = S.getCanvas(); d = D(c)
    for n, (i, q) in enumerate(cells):
        c.save(); c.translate(n % cols * tw, n // cols * th); c.clipRect(skia.Rect.MakeWH(tw, th)); c.scale(.25, .25); render_frame(d, v.SHOTS, i, v.SHOTS[i].dur * q, v.META); d.text(str(i), 1880, 1040, 70, "#ff00aa", out="#ffffff", align="r"); c.restore()
    S.makeImageSnapshot().save(out, skia.kPNG)
