"""Hand-drawn vector toolkit: primitives + the stick-figure cast."""
import math, os
import skia

W, H = 1920, 1080
INK = "#1b1b22"
_F = os.path.join(os.path.dirname(__file__), "fonts")
TF_BIG = skia.Typeface.MakeFromFile(os.path.join(_F, "LuckiestGuy-Regular.ttf"))
TF_HAND = skia.Typeface.MakeFromFile(os.path.join(_F, "PatrickHand-Regular.ttf"))


def col(c, a=1.0):
    if isinstance(c, int):
        return c
    c = c.lstrip("#")
    return skia.Color(int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), int(255 * a))


def ease(p):
    p = max(0.0, min(1.0, p))
    return p * p * (3 - 2 * p)


def pop(p):
    """0 -> 1 with overshoot."""
    if p <= 0: return 0.0
    if p >= 1: return 1.0
    p -= 1
    return 1 + 2.7 * p ** 3 + 1.7 * p ** 2


class D:
    def __init__(self, canvas):
        self.cv = canvas
        self.t = 0.0          # shot clock
        self.seed = 0         # changes a few times a second => "boiling" lines
        self.sw = 7

    # -- paints
    seg, dev = 18, 1.3     # wobble: segment length + deviation

    def _pe(self):
        return skia.DiscretePathEffect.Make(self.seg, self.dev, self.seed)

    def _small(self, r):
        """Finer wobble for small round things so they stay round."""
        self.seg, self.dev = max(2.0, min(18, r * .32)), min(1.3, r * .022)

    def fillp(self, c, a=1.0, wob=True):
        p = skia.Paint(AntiAlias=True, Color=col(c, a))
        if wob: p.setPathEffect(self._pe())
        return p

    def strokep(self, c=INK, w=7, a=1.0, wob=True):
        p = skia.Paint(AntiAlias=True, Color=col(c, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                       StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
        if wob: p.setPathEffect(self._pe())
        return p

    def path(self, p, fill=None, ink=INK, w=None, a=1.0):
        w = self.sw if w is None else w
        if fill: self.cv.drawPath(p, self.fillp(fill, a))
        if ink and w: self.cv.drawPath(p, self.strokep(ink, w, a))

    # -- shapes
    def r(self, x, y, w, h, fill=None, rad=0, sw=None, ink=INK, a=1.0):
        p = skia.Path()
        rc = skia.Rect.MakeXYWH(x, y, w, h)
        p.addRoundRect(rc, rad, rad) if rad else p.addRect(rc)
        self._small(min(abs(w), abs(h), 60)); self.path(p, fill, ink, sw, a); self.seg, self.dev = 18, 1.3

    def c(self, x, y, r, fill=None, sw=None, ink=INK, a=1.0, ry=None):
        p = skia.Path(); ry = ry or r
        p.addOval(skia.Rect.MakeLTRB(x - r, y - ry, x + r, y + ry))
        self._small(min(r, ry)); self.path(p, fill, ink, sw, a); self.seg, self.dev = 18, 1.3

    def l(self, *pts, w=7, ink=INK, a=1.0):
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        self.cv.drawPath(p, self.strokep(ink, w, a))

    def p(self, pts, fill=None, sw=None, ink=INK, a=1.0, close=True):
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        if close: p.close()
        self.path(p, fill, ink, sw, a)

    def blob(self, pts, fill=None, sw=None, ink=INK, a=1.0):
        """Smooth closed curve through the points."""
        n = len(pts); p = skia.Path(); p.moveTo(*pts[0])
        for i in range(n):
            a0, b, c_, d = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
            p.cubicTo(b[0] + (c_[0] - a0[0]) / 6, b[1] + (c_[1] - a0[1]) / 6,
                      c_[0] - (d[0] - b[0]) / 6, c_[1] - (d[1] - b[1]) / 6, *c_)
        p.close(); self.path(p, fill, ink, sw, a)

    def arc(self, x, y, r, a0, a1, w=6, ink=INK, ry=None, fill=None):
        ry = ry or r; p = skia.Path()
        p.addArc(skia.Rect.MakeLTRB(x - r, y - ry, x + r, y + ry), a0, a1)
        self._small(min(r, ry))
        if fill: self.cv.drawPath(p, self.fillp(fill))
        self.cv.drawPath(p, self.strokep(ink, w)); self.seg, self.dev = 18, 1.3

    # -- text
    def tw(self, s, size, big=True):
        return skia.Font(TF_BIG if big else TF_HAND, size).measureText(s)

    def text(self, s, x, y, size, fill="#ffffff", big=True, out=None, ow=None, align="c", a=1.0, maxw=None):
        lines = s.split("\n")
        if maxw:
            wmax = max(self.tw(q, size, big) for q in lines)
            if wmax > maxw: size *= maxw / wmax
        f = skia.Font(TF_BIG if big else TF_HAND, size); lh = size * (1.04 if big else 1.08)
        y0 = y - (len(lines) - 1) * lh / 2 + size * (.36 if big else .3)
        for i, q in enumerate(lines):
            wd = f.measureText(q)
            xx = x - wd / 2 if align == "c" else x if align == "l" else x - wd
            b = skia.TextBlob.MakeFromString(q, f)
            if not b: continue
            if out: self.cv.drawTextBlob(b, xx, y0 + i * lh, self.strokep(out, ow or size * .2, a, wob=False))
            self.cv.drawTextBlob(b, xx, y0 + i * lh, self.fillp(fill, a, wob=False))

    # -- transforms
    def at(self, x=0, y=0, s=1, rot=0, sx=None):
        d = self
        class _C:
            def __enter__(s_):
                d.cv.save(); d.cv.translate(x, y); d.cv.rotate(rot)
                d.cv.scale(s if sx is None else sx, s)
            def __exit__(s_, *e): d.cv.restore()
        return _C()


# ─────────────────────────── the cast ───────────────────────────
# angles: 0 = straight down, + = towards screen right. (upper, lower) for each limb
POSES = {
    "stand":  dict(L=(-14, -6),   R=(14, 6),    l=(-7, -4), r=(7, 4)),
    "hips":   dict(L=(-52, 42),   R=(52, -42),  l=(-12, -6), r=(12, 6)),
    "wave":   dict(L=(-14, -6),   R=(125, 168), l=(-7, -4), r=(7, 4)),
    "point":  dict(L=(-14, -6),   R=(84, 88),   l=(-9, -4), r=(9, 4)),
    "pointL": dict(L=(-84, -88),  R=(14, 6),    l=(-9, -4), r=(9, 4)),
    "up":     dict(L=(-14, -6),   R=(158, 172), l=(-7, -4), r=(7, 4)),
    "cheer":  dict(L=(-140, -165), R=(140, 165), l=(-14, -8), r=(14, 8)),
    "shrug":  dict(L=(-34, -112), R=(34, 112),  l=(-7, -4), r=(7, 4)),
    "panic":  dict(L=(-118, -222), R=(118, 222), l=(-12, -4), r=(12, 4)),
    "phone":  dict(L=(-14, -6),   R=(58, 192),  l=(-7, -4), r=(7, 4)),
    "hold":   dict(L=(38, 92),    R=(46, 96),   l=(-7, -4), r=(7, 4)),
    "read":   dict(L=(-30, 62),   R=(30, 118),  l=(-7, -4), r=(7, 4)),
    "cross":  dict(L=(-26, 76),   R=(26, -76),  l=(-9, -4), r=(9, 4)),
    "shake":  dict(L=(-14, -6),   R=(64, 82),   l=(-9, -4), r=(9, 4)),
    "sad":    dict(L=(-4, 4),     R=(4, -4),    l=(-5, -3), r=(5, 3), tilt=10),
    "sit":    dict(L=(26, 62),    R=(34, 58),   l=(82, 2), r=(88, 6)),
    "sitsad": dict(L=(22, 120),   R=(30, 135),  l=(82, 2), r=(88, 6), tilt=12, lean=8),
    "sitphone": dict(L=(26, 62),  R=(52, 180),  l=(82, 2), r=(88, 6)),
    "sitbet": dict(L=(26, 62),    R=(78, 88),   l=(82, 2), r=(88, 6)),
    "kneel":  dict(L=(40, 80),    R=(58, 84),   l=(4, -86), r=(78, -2), lean=8),
}
FACE_WHITE = "#fffdf6"


def _lerp(a, b, k): return a + (b - a) * k


def mixpose(a, b, k):
    a, b = POSES[a], POSES[b]; out = {}
    for j in "LRlr": out[j] = (_lerp(a[j][0], b[j][0], k), _lerp(a[j][1], b[j][1], k))
    for j in ("tilt", "lean"): out[j] = _lerp(a.get(j, 0), b.get(j, 0), k)
    return out


def _pt(x, y, ang, ln):
    a = math.radians(ang); return x + math.sin(a) * ln, y + math.cos(a) * ln


def person(d, t, pose="stand", face="flat", shirt="#f4b73f", pants="#3f5f9e", hair="messy", hairc="#4a3022",
           look=0, talk=None, walk=False, holding=None, fit=None, tie="#c8402f", lying=False, pose_from=None, k=1.0,
           glasses=False, shades=False, beard=False, hat=None, old=False, sweat=False, phase=0.0, clock=None, mirrored=False, **_):
    """Feet at (0,0); ~440 units tall. look -1..1 turns the face; `fit` in suit/hoodie/vest/dress/apron/overall"""
    ck = d.t if clock is None else clock
    P = mixpose(pose_from or pose, pose, ease(k))
    legL, legR, armL, armR = P["l"], P["r"], P["L"], P["R"]
    bob = math.sin(ck * 2.6 + phase) * 2.5
    if walk:
        w = math.sin(ck * 11 + phase); bob = -abs(w) * 9
        legL = (w * 32, w * 32 - 22 * max(0, -w)); legR = (-w * 32, -w * 32 - 22 * max(0, w))
        if pose == "stand": armL = (-w * 30, -w * 30 + 22); armR = (w * 30, w * 30 + 22)
    if face in ("panic", "shock") and not walk: bob += math.sin(ck * 40) * 1.2
    UL, LL, UA, LA = 74, 76, 72, 66
    def foot(h): return _pt(*_pt(0, 0, h[0], UL), h[1], LL)[1]
    hy = -max(foot(legL), foot(legR)) - 8
    dress = fit == "dress"
    # legs
    for s_, h in ((-1, legL), (1, legR)):
        a = (s_ * 20, hy); b = _pt(*a, h[0], UL); c_ = _pt(*b, h[1], LL)
        pc = FACE_WHITE if dress else pants
        d.l(a, b, c_, w=36); d.l(a, b, c_, w=23, ink=pc)
        d.r(c_[0] - 13, c_[1] - 12, 44, 22, "#2b2b35", 10, 5)
    lean = P["lean"]
    d.cv.save(); d.cv.translate(0, hy); d.cv.rotate(lean); d.cv.translate(0, bob)
    sy = -132
    def arm(s_, h, front):
        a = (s_ * 46, sy + 16); b = _pt(*a, h[0], UA); c_ = _pt(*b, h[1], LA)
        sl = shirt
        d.l(a, b, c_, w=34); d.l(a, b, c_, w=21, ink=sl)
        d.c(c_[0], c_[1], 16, FACE_WHITE, 6)
        return c_
    behind = pose in ("hold", "sit", "sitphone", "sitbet", "sitsad", "read", "cross", "kneel")
    hand = None
    if behind: arm(-1, armL, False)
    # torso
    if dress:
        d.blob([(-40, sy), (40, sy), (52, -50), (78, 36), (0, 46), (-78, 36), (-52, -50)], shirt)
    else:
        d.r(-56, sy, 112, 146, shirt, 32)
    if fit == "suit":
        d.p([(-22, sy + 2), (22, sy + 2), (0, sy + 78)], "#ffffff", 5)
        d.p([(-9, sy + 8), (9, sy + 8), (5, sy + 20), (10, sy + 58), (0, sy + 72), (-10, sy + 58), (-5, sy + 20)], tie, 4)
        d.l((0, sy + 80), (0, 8), w=5)
    elif fit == "hoodie":
        d.arc(0, sy + 8, 32, 10, 160, 6); d.l((-12, sy + 32), (-14, sy + 60), w=5, ink="#ffffff"); d.l((12, sy + 32), (14, sy + 60), w=5, ink="#ffffff")
        d.r(-34, -46, 68, 38, None, 12, 5)
    elif fit == "vest":
        d.p([(-24, sy + 2), (24, sy + 2), (0, sy + 62)], "#ffffff", 5); d.p([(-20, sy + 14), (20, sy + 30), (20, sy + 14), (-20, sy + 30)], tie, 4)
        for q in (0, 1, 2): d.c(0, sy + 80 + q * 22, 4, "#f7d154", 2)
    elif fit == "overall":
        d.r(-38, sy + 48, 76, 96, pants, 8, 6); d.l((-30, sy + 50), (-36, sy + 4), w=12, ink=pants); d.l((30, sy + 50), (36, sy + 4), w=12, ink=pants)
    elif fit == "apron":
        d.r(-36, sy + 40, 72, 110, "#ffffff", 10, 6)
    # head
    d.cv.save(); d.cv.translate(0, sy - 8); d.cv.rotate(P["tilt"] + math.sin(ck * 1.7 + phase) * 1.6)
    _head(d, ck, face, hair, hairc, look, talk, glasses, shades, beard, hat, old, sweat, phase)
    d.cv.restore()
    if not behind: arm(-1, armL, False)
    hand = arm(1, armR, True)
    if holding:
        from .props import PROPS
        nm, hs, kw = (holding + (1, {}))[:3] if len(holding) < 3 else holding
        with d.at(hand[0], hand[1] - 4, hs, sx=-hs if mirrored else None): PROPS[nm](d, t, **kw)
        d.c(hand[0], hand[1], 15, FACE_WHITE, 6)
    d.cv.restore()


def _head(d, t, face, hair, hc, look, talk, glasses, shades, beard, hat, old, sweat, phase):
    R = 74; cy = -66; lx = look * 24
    back = {"long": [(-80, cy - 20), (-50, cy - 88), (50, cy - 88), (80, cy - 20), (92, cy + 92), (40, cy + 70), (-40, cy + 70), (-92, cy + 92)]}
    if hair == "long": d.blob(back["long"], hc)
    if hair == "bun": d.c(0, cy - 94, 30, hc)
    d.c(0, cy, R, FACE_WHITE)
    # hair front
    if hair == "messy":
        d.blob([(-74, cy - 14), (-86, cy - 52), (-60, cy - 62), (-58, cy - 94), (-22, cy - 82), (-2, cy - 108), (24, cy - 84), (58, cy - 92), (58, cy - 62), (84, cy - 46), (73, cy - 12), (44, cy - 40), (0, cy - 46), (-44, cy - 40)], hc)
    elif hair == "short":
        d.blob([(-74, cy - 8), (-76, cy - 50), (-40, cy - 84), (10, cy - 88), (56, cy - 72), (77, cy - 38), (73, cy - 6), (56, cy - 40), (0, cy - 50), (-54, cy - 38)], hc)
    elif hair == "slick":
        d.blob([(-75, cy - 6), (-82, cy - 46), (-50, cy - 84), (14, cy - 96), (70, cy - 74), (76, cy - 34), (40, cy - 52), (-20, cy - 48), (-58, cy - 28)], hc)
    elif hair in ("bun", "long"):
        d.blob([(-74, cy - 2), (-76, cy - 46), (-40, cy - 80), (0, cy - 84), (40, cy - 80), (76, cy - 46), (74, cy - 2), (48, cy - 36), (6, cy - 54), (-46, cy - 34)], hc)
    elif hair == "side":
        for s in (-1, 1): d.blob([(s * 74, cy - 34), (s * 92, cy - 18), (s * 88, cy + 14), (s * 72, cy + 16), (s * 70, cy - 8)], hc)
    if hat == "cap":
        d.blob([(-78, cy - 28), (-66, cy - 76), (0, cy - 100), (66, cy - 76), (78, cy - 28), (0, cy - 40)], "#c8402f"); d.r(20 if look >= 0 else -120, cy - 44, 100, 18, "#c8402f", 9)
    if hat == "beanie":
        d.blob([(-76, cy - 22), (-66, cy - 78), (0, cy - 104), (66, cy - 78), (76, cy - 22), (0, cy - 36)], "#4a8f6d"); d.r(-80, cy - 48, 160, 26, "#3c7659", 10)
    if hat == "party":
        d.p([(-36, cy - 66), (36, cy - 66), (6, cy - 160)], "#ef5d8f"); d.c(6, cy - 162, 12, "#f7d154", 5); d.l((-20, cy - 90), (24, cy - 100), w=6, ink="#ffffff")
    if beard:
        d.blob([(-70, cy + 14), (-34, cy + 18), (0, cy + 12), (34, cy + 18), (70, cy + 14), (54, cy + 68), (0, cy + 92), (-54, cy + 68)], hc)
    # eyes
    blink = ((t + phase * 1.37) % 3.3) < .12
    ex, ey = 25, cy - 4
    eye = dict(shock="big", panic="big", dead="x", tired="half", sleep="closed", happy="arc", sly="half").get(face, "dot")
    for s in (-1, 1):
        x = s * ex + lx
        if shades: continue
        if eye == "x":
            d.l((x - 10, ey - 10), (x + 10, ey + 10), w=6); d.l((x + 10, ey - 10), (x - 10, ey + 10), w=6)
        elif eye == "closed" or blink: d.l((x - 11, ey + 2), (x + 11, ey + 2), w=6)
        elif eye == "arc": d.arc(x, ey + 6, 11, 180, 180, 6)
        elif eye == "big":
            d.c(x, ey, 18, "#ffffff", 5); d.c(x + look * 5, ey, 6, INK, 0)
        else:
            d.c(x, ey, 8, INK, 0, ry=11)
            if eye == "half": d.l((x - 14, ey - 5), (x + 14, ey - 5), w=6)
        if face == "tired": d.arc(x, ey + 10, 13, 20, 140, 4, "#8a86a0")
        # brows
        by = ey - 27
        if face == "angry": d.l((x - s * 14, by + 12), (x + s * 14, by - 2), w=7)
        elif face in ("sad", "worried", "cry"): d.l((x - s * 13, by - 2), (x + s * 13, by + 8), w=6)
        elif face in ("shock", "panic"): d.arc(x, by, 14, 190, 160, 5)
        elif face == "sly" and s == 1: d.arc(x, by + 2, 14, 190, 160, 6)
    if shades:
        for s in (-1, 1): d.r(s * ex + lx - 24, ey - 15, 48, 30, INK, 9, 4)
        d.l((lx - 60, ey - 8), (lx + 60, ey - 8), w=7)
    if glasses:
        for s in (-1, 1): d.c(s * ex + lx, ey, 21, None, 5)
        d.l((lx - 5, ey), (lx + 5, ey), w=5)
    if old:
        for s in (-1, 1): d.l((s * 50 + lx, ey + 4), (s * 58 + lx, ey - 2), w=4); d.l((s * 50 + lx, ey + 10), (s * 60 + lx, ey + 12), w=4)
    # mouth
    mx, my = lx, cy + 34
    talking = talk and talk(t)
    if talking:
        o = 5 + 12 * abs(math.sin(t * 15 + phase)); d.c(mx, my, 15, "#7c2a30", 5, ry=o)
    elif face in ("smile", "sly", "happy"): d.arc(mx + (6 if face == "sly" else 0), my - 12, 24, 20, 140, 6)
    elif face == "grin":
        p = skia.Path(); p.moveTo(mx - 30, my - 8); p.quadTo(mx, my - 2, mx + 30, my - 8); p.quadTo(mx, my + 40, mx - 30, my - 8); d.path(p, "#ffffff", w=5)
    elif face in ("sad", "cry", "worried"): d.arc(mx, my + 16, 20, 205, 130, 6)
    elif face == "shock": d.c(mx, my + 2, 12, "#7c2a30", 5, ry=16)
    elif face == "panic":
        d.p([(mx - 26, my - 6), (mx - 13, my + 6), (mx, my - 6), (mx + 13, my + 6), (mx + 26, my - 6)], None, 6, close=False)
    elif face == "angry": d.arc(mx, my + 14, 18, 200, 140, 7)
    else: d.l((mx - 16, my), (mx + 16, my), w=6)
    if face == "cry":
        q = (t * 1.2) % 1
        for s in (-1, 1): d.c(s * 32 + lx, cy + 16 + q * 44, 8, "#6cc0ee", 3, ry=11)
    if sweat or face == "panic":
        q = (t * .9) % 1; d.c(60, cy - 34 + q * 40, 8, "#6cc0ee", 3, ry=12)
