"""Prop library. Each prop is f(d, t, **kw), drawn around (0,0).
Things that stand on the floor have their base at y=0; everything else is centred. t = seconds since it appeared."""
import math, random
import skia
from .draw import INK, ease, pop, person, FACE_WHITE, col

PROPS = {}
def prop(f): PROPS[f.__name__] = f; return f


PROPS["person"] = person

# ───────── words
@prop
def big(d, t, text="", size=120, fill="#ffffff", out=INK, **_): d.text(text, 0, 0, size, fill, out=out, ow=size * .22)
@prop
def label(d, t, text="", size=54, fill="#fff3b0", fg=INK, **_):
    ls = text.split("\n"); w = max(d.tw(q, size, False) for q in ls) + size * .9; h = len(ls) * size * 1.08 + size * .5
    d.r(-w / 2, -h / 2, w, h, fill, 14); d.text(text, 0, 0, size, fg, big=False)
@prop
def bubble(d, t, text="", size=50, tail=-1, fill="#ffffff", **_):
    ls = text.split("\n"); w = max(d.tw(q, size, False) for q in ls) + size * 1.4; h = len(ls) * size * 1.08 + size * .9
    x = tail * w * .24
    d.r(-w / 2, -h / 2, w, h, fill, 36)
    d.p([(x - 20, h / 2 - 5), (x + 20, h / 2 - 5), (x + tail * 34, h / 2 + 46)], fill, 0)
    d.l((x - 20, h / 2 - 2), (x + tail * 34, h / 2 + 46), (x + 20, h / 2 - 2)); d.text(text, 0, 0, size, INK, big=False)
@prop
def money(d, t, text="", up=True, size=110, **_): d.text(text, 0, 0, size, "#5fd06f" if up else "#ff5a4f", out=INK, ow=size * .22)
@prop
def stamp(d, t, text="DENIED", fill="#d8392f", size=110, **_):
    w = d.tw(text, size) + 60
    with d.at(rot=-9): d.r(-w / 2, -size * .7, w, size * 1.35, None, 14, 12, fill); d.text(text, 0, 0, size, fill)
@prop
def arrow(d, t, c="#ffd23f", ln=200, **_):
    d.p([(0, -22), (ln - 70, -22), (ln - 70, -58), (ln, 0), (ln - 70, 58), (ln - 70, 22), (0, 22)], c)
@prop
def cross(d, t, s2=100, **_): d.l((-s2, -s2), (s2, s2), w=34); d.l((s2, -s2), (-s2, s2), w=34); d.l((-s2, -s2), (s2, s2), w=20, ink="#e5453a"); d.l((s2, -s2), (-s2, s2), w=20, ink="#e5453a")
@prop
def clock(d, t, h=3, m=14, spin=0, **_):
    d.c(0, 0, 110, "#ffffff", 10)
    for i in range(12): a = i * math.pi / 6; d.l((math.sin(a) * 88, -math.cos(a) * 88), (math.sin(a) * 98, -math.cos(a) * 98), w=6)
    mm = m + t * spin; hh = h + mm / 60
    a = hh * math.pi / 6; b = mm * math.pi / 30
    d.l((0, 0), (math.sin(a) * 50, -math.cos(a) * 50), w=12); d.l((0, 0), (math.sin(b) * 80, -math.cos(b) * 80), w=8); d.c(0, 0, 9, INK, 0)
@prop
def digital(d, t, text="3:14", c="#ff5a4f", **_):
    d.r(-170, -80, 340, 160, "#2b2b35", 22); d.r(-145, -58, 290, 116, "#121217", 10, 4); d.text(text, 0, 0, 92, c, a=1 if t % 1 < .75 else .75)
@prop
def calendar(d, t, text="1", top="RENT", c="#d8392f", **_):
    d.r(-110, -120, 220, 240, "#ffffff", 14); d.r(-110, -120, 220, 66, c, 14); d.text(top, 0, -87, 42, maxw=190); d.text(text, 0, 34, 116, INK, maxw=190)
    for x in (-60, 60): d.l((x, -138), (x, -106), w=10)

# ───────── paper + phones
@prop
def paper(d, t, title="", lines=6, body="", w=380, h=480, fill="#fffdf2", tc=INK, size=44, sign=None, **_):
    d.r(-w / 2, -h / 2, w, h, fill, 8)
    y = -h / 2 + 62
    if title: d.text(title, 0, y, 52, tc, maxw=w - 50); y += 64
    if body: d.text(body, 0, y + (h / 2 - y) / 2 - (20 if sign else 10), size, INK, big=False)
    else:
        for i in range(lines): d.l((-w / 2 + 40, y + i * 42), (w / 2 - 40 - (i * 53 % 90), y + i * 42), w=5, ink="#b9b4a5")
    if sign: d.l((-w / 2 + 40, h / 2 - 46), (w / 2 - 40, h / 2 - 46), w=4); d.text(sign, 0, h / 2 - 72, 46, "#2d55b8", big=False)
@prop
def contract(d, t, title="CONTRACT", n=7, **_):
    for i in range(n): d.r(-200 + (i % 2) * 6, 250 - i * 16 - 40, 400, 36, "#f1ecdb", 4, 5)
    with d.at(0, -60): paper(d, t, title, 6, w=390, h=440)
@prop
def phone(d, t, title="", body="", c="#58a6ff", ring=False, dark=False, size=44, hand=True, buttons=False, **_):
    j = math.sin(t * 60) * 5 if ring and t % 1.6 < 1 else 0
    with d.at(j, 0, rot=j * .5):
        if hand: d.blob([(-150, 210), (-190, 60), (-150, 40), (-120, 160), (120, 160), (170, 40), (205, 80), (160, 250), (120, 420), (-120, 420)], FACE_WHITE)
        d.r(-140, -260, 280, 520, "#23232c", 38); d.r(-122, -236, 244, 472, "#171a2b" if dark else "#eaf3ff", 24, 4)
        d.r(-36, -228, 72, 16, "#23232c", 8, 0)
        if title: d.r(-122, -190, 244, 72, c, 0, 0); d.text(title, 0, -154, 42, maxw=220)
        d.text(body, 0, 0 if not buttons else -40, size, "#ffffff" if dark else INK, big=False)
        if buttons: d.c(-58, 150, 38, "#e5453a"); d.c(58, 150, 38, "#4fbf60")
    if ring and t % 1.6 < 1:
        for s in (-1, 1):
            for k in (0, 1): d.arc(s * 170, -120, 40 + k * 40, -45 if s > 0 else 135, 90, 9, "#ffd23f")
@prop
def smallphone(d, t, c="#58a6ff", **_): d.r(-17, -46, 34, 62, "#23232c", 7, 5); d.r(-11, -39, 22, 46, c, 3, 0)
@prop
def threephones(d, t, **_):
    for i, (n, c) in enumerate((("HIM", "#58a6ff"), ("FAMILY", "#4fbf60"), ("NEVER", "#e5453a"))):
        if t > i * .5:
            with d.at((i - 1) * 330, 0, pop(min(1, (t - i * .5) / .35))): phone(d, t, n, ["", "", "DO NOT\nANSWER"][i], c, hand=False)
@prop
def laptop(d, t, body="", c="#dff0ff", **_):
    d.r(-230, -310, 460, 290, "#3a3a46", 18); d.r(-208, -290, 416, 246, c, 8, 4); d.p([(-260, -22), (260, -22), (300, 10), (-300, 10)], "#9a9aac")
    if body: d.text(body, 0, -166, 48, INK, maxw=390)
@prop
def video(d, t, title="", **_):
    d.r(-330, -210, 660, 420, "#23232c", 20); d.r(-306, -188, 612, 330, "#8fd3f4", 6, 4)
    d.r(-306, 160, 612, 14, "#6a6a78", 6, 0); d.r(-306, 160, min(612, 60 + t * 40), 14, "#e5453a", 6, 0)
    if title: d.text(title, 0, -150, 48, out=INK, ow=12, maxw=580)
@prop
def envelope(d, t, c="#fff3d6", **_): d.r(-190, -120, 380, 240, c, 10); d.l((-190, -112), (0, 30), (190, -112)); d.c(0, 24, 26, "#c8402f")
@prop
def napkin(d, t, text="5.26%", **_):
    d.p([(-230, -190), (220, -210), (235, 190), (-215, 210)], "#ffffff"); d.p([(-205, -165), (196, -183), (208, 165), (-190, 183)], None, 3, "#c9d8e8"); d.text(text, 0, 0, 130, "#2d55b8", big=False)
@prop
def chart(d, t, up=True, **_):
    d.r(-300, -220, 600, 440, "#ffffff", 14); d.l((-250, -170), (-250, 170), (250, 170), w=8)
    pts = [(-240, 120), (-150, 60), (-60, 95), (40, -10), (130, 20), (230, -140)]
    if not up: pts = [(x, -y) for x, y in pts]
    n = min(len(pts), 2 + int(t * 5)); d.l(*pts[:n], w=14, ink="#4fbf60" if up else "#e5453a")
@prop
def bars(d, t, items=(), **_):
    """items: (label, value 0-1, colour)"""
    for i, (n, v, c) in enumerate(items):
        k = ease((t - i * .45) / .5); h = 420 * v * k
        if k > 0: d.r(-len(items) * 95 + i * 190 + 20, -h, 150, h, c); d.text(n, -len(items) * 95 + i * 190 + 95, -h / 2, 46, "#ffffff", out=INK, ow=12, maxw=176)

# ───────── money
@prop
def bill(d, t, **_): d.r(-100, -48, 200, 96, "#8fd694", 6); d.c(0, 0, 28, "#c8efc9", 5); d.text("$", 0, 0, 44, INK)
@prop
def cash(d, t, n=5, **_):
    for i in range(n):
        with d.at((i * 37 % 11) - 5, -i * 26): d.r(-110, -52, 220, 52, "#8fd694", 6); d.r(-24, -52, 48, 52, "#fff3b0", 0, 5)
@prop
def coin(d, t, **_): d.c(0, 0, 46, "#ffd23f"); d.text("$", 0, 0, 52, INK)
@prop
def rain(d, t, kind="bill", n=16, w=1900, h=1100, spd=330, s=.8, seed=3, **kw):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(-w / 2, w / 2); y = (rnd.uniform(0, h) + t * spd * rnd.uniform(.8, 1.2)) % h - h / 2
        with d.at(x, y, s, rot=math.sin(t * 2 + i) * 30): PROPS[kind](d, t, **kw)
@prop
def jar(d, t, text="REPAIRS", fillp=.5, **_):
    k = fillp * ease(t / 1.5); d.r(-95, -260, 190, 260, "#e6f5fb", 30); 
    if k > .02: d.r(-88, -8 - 215 * k, 176, 208 * k + 5, "#8fd694", 18, 4)
    d.r(-80, -290, 160, 36, "#b98a57", 10); d.r(-78, -160, 156, 62, "#fff3b0", 6, 5); d.text(text, 0, -129, 40, INK, maxw=140)
@prop
def chips(d, t, n=6, c="#d8392f", **_):
    for i in range(n): d.r(-52, -24 - i * 21, 104, 24, c, 9, 5); d.r(-14, -22 - i * 21, 28, 18, "#ffffff", 3, 0)
@prop
def chipwall(d, t, cols=6, n=8, **_):
    cs = ["#d8392f", "#2d55b8", "#2e9e5b", "#23232c", "#8a4fc0"]
    for i in range(cols):
        if t > i * .12:
            with d.at((i - (cols - 1) / 2) * 112, 0): chips(d, t, n - (i * 5 % 4), cs[i % 5])
@prop
def stackedcards(d, t, hand=("A", "8"), **_):
    for i, v in enumerate(hand):
        with d.at((i - .5) * 120, 0, rot=(i - .5) * 14): d.r(-75, -105, 150, 210, "#ffffff", 14); d.text(v, 0, -14, 100, "#d8392f" if i % 2 == 0 else INK); d.text("♥" if 0 else "", 0, 60, 40, INK)

# ───────── house stuff
@prop
def house(d, t, c="#e9c46a", sad=False, units=2, sign=None, **_):
    d.r(-270, -470, 540, 470, c); d.p([(-320, -460), (0, -660), (320, -460)], "#a8503c")
    d.r(120, -650, 60, 110, "#8c8c9a")
    for y in ((-400, -190) if units == 2 else (-300,)):
        for x in (-190, 70):
            if y == -190 and x == 70: continue
            d.r(x, y, 120, 110, "#bfe6f7"); d.l((x + 60, y), (x + 60, y + 110), w=5); d.l((x, y + 55), (x + 120, y + 55), w=5)
    d.r(60, -190, 110, 190, "#6b4632"); d.c(150, -90, 8, "#ffd23f", 4)
    if sad:
        d.l((-120, -470), (-90, -410), (-120, -370), (-80, -320), w=6); d.r(-200, -395, 140, 26, "#b98a57"); d.r(-70, -580, 90, 50, "#2f6f9f")
    if sign:
        d.l((-360, 0), (-360, -220), w=14); d.r(-470, -270, 220, 110, "#ffffff", 8); d.text(sign, -360, -215, 48, "#d8392f", maxw=200)
@prop
def door(d, t, c="#8a5a3c", num="", open=False, **_):
    d.r(-125, -480, 250, 480, "#3b2a22")
    if open: d.r(-125, -480, 250, 480, "#ffe9a8"); d.p([(-125, -480), (-215, -440), (-215, 40), (-125, 0)], c)
    else:
        d.r(-110, -465, 220, 465, c); d.r(-80, -430, 160, 160, None, 6, 5); d.r(-80, -230, 160, 180, None, 6, 5); d.c(82, -240, 12, "#ffd23f", 5)
        if num: d.text(num, 0, -350, 70, "#ffd23f")
@prop
def key(d, t, **_): d.c(-60, 0, 44, "#ffd23f"); d.c(-60, 0, 18, "#ffffff", 5); d.r(-18, -12, 150, 24, "#ffd23f", 4); d.r(80, 10, 18, 34, "#ffd23f", 2); d.r(110, 10, 18, 26, "#ffd23f", 2)
@prop
def granola(d, t, **_): d.p([(-110, -36), (110, -36), (122, 0), (110, 36), (-110, 36), (-122, 0)], "#5fae6b"); d.text("GRANOLA", 0, 0, 38, maxw=190)
@prop
def cheese(d, t, price="", **_):
    d.p([(-130, 60), (130, 60), (130, -20), (-130, 10)], "#ffd23f"); d.p([(-130, 10), (130, -20), (40, -80)], "#ffe278")
    for x, y, r in ((-60, 38, 13), (20, 25, 17), (90, 36, 10)): d.c(x, y, r, "#e0a920", 5)
    if price: label_ = PROPS["label"]; 
    if price:
        with d.at(120, -90, rot=10): PROPS["label"](d, t, price, 50, "#ffffff")
@prop
def heater(d, t, broken=True, **_):
    d.r(-90, -360, 180, 360, "#e8e8ee", 40); d.r(-50, -120, 100, 70, "#3a3a46", 8); d.l((-40, -360), (-40, -430), w=16); d.l((40, -360), (40, -430), w=16)
    if broken: smoke(d, t); 
@prop
def smoke(d, t, y=-380, c="#c9c9d3", **_):
    for i in range(5):
        q = (t * .6 + i / 5) % 1; d.c(math.sin(q * 6 + i) * 40, y - q * 190, 22 + q * 40, c, 5, a=1 - q)
@prop
def fridge(d, t, broken=True, **_):
    d.r(-110, -430, 220, 430, "#bfe0e8", 20); d.l((-110, -280), (110, -280)); d.l((-80, -330), (-80, -390), w=12); d.l((-80, -240), (-80, -120), w=12)
    if broken: d.blob([(-160, -4), (-60, -22), (90, -18), (190, 0), (120, 26), (-80, 28)], "#6cc0ee"); d.l((30, -230), (60, -190), (30, -160), (66, -120), w=6)
@prop
def toilet(d, t, **_):
    d.r(-90, -310, 180, 150, "#ffffff", 16); d.blob([(-90, -150), (0, -168), (150, -150), (120, -70), (50, -40), (60, 0), (-60, 0), (-50, -50)], "#ffffff"); d.c(-50, -270, 10, "#c9c9d3", 4)
@prop
def pipe(d, t, burst=True, **_):
    d.r(-420, -30, 330, 60, "#9aa3b5"); d.r(-20, -30, 420, 60, "#9aa3b5"); d.r(-110, -44, 34, 88, "#7a8396"); d.r(-34, -44, 34, 88, "#7a8396")
    if burst:
        rnd = random.Random(5)
        for i in range(26):
            q = (t * 1.6 + rnd.random()) % 1; a = rnd.uniform(-1.3, 1.3); d.c(-55 + math.sin(a) * 260 * q, -200 * math.cos(a) * q + 420 * q * q, 13 * (1.2 - q) + 4, "#6cc0ee", 3)
@prop
def water(d, t, w=2000, h=130, **_):
    k = ease(t / 1.2); p = skia.Path(); p.moveTo(-w / 2, 0)
    for i in range(41): p.lineTo(-w / 2 + i * w / 40, -h * k + math.sin(i * .9 + t * 4) * 9)
    p.lineTo(w / 2, 0); p.close(); d.path(p, "#6cc0ee", a=.82)
@prop
def drips(d, t, n=5, w=500, h=700, **_):
    rnd = random.Random(2)
    for i in range(n): q = (t * 1.1 + rnd.random()) % 1; d.c(rnd.uniform(-w / 2, w / 2), q * q * h, 11, "#6cc0ee", 4, ry=17)
@prop
def stain(d, t, **_): d.blob([(-230, -20), (-100, -46), (60, -30), (230, -44), (270, 16), (130, 48), (-20, 34), (-180, 52)], "#c7a76a", 5); d.blob([(-120, -8), (0, -20), (130, -10), (100, 20), (-60, 22)], "#a88548", 0)
@prop
def valve(d, t, **_):
    d.c(0, 0, 110, "#d8392f", 10); d.c(0, 0, 70, "#ffffff", 8)
    for a in (0, 60, 120):
        r = math.radians(a); d.l((-math.cos(r) * 100, -math.sin(r) * 100), (math.cos(r) * 100, math.sin(r) * 100), w=22, ink="#d8392f")
    d.c(0, 0, 26, "#9aa3b5")
@prop
def toolbox(d, t, **_): d.r(-120, -110, 240, 110, "#c8402f", 10); d.arc(0, -108, 50, 180, 180, 14); d.r(-24, -84, 48, 30, "#ffd23f", 5, 5)
@prop
def wrench(d, t, **_): d.r(-14, -110, 28, 170, "#9aa3b5", 10); d.arc(0, -130, 34, -50, 280, 22); d.arc(0, -130, 34, -45, 270, 12, "#9aa3b5")
@prop
def ladder(d, t, **_):
    for x in (-60, 60): d.l((x, 0), (x, -470), w=18, ink="#b98a57")
    for i in range(7): d.l((-60, -40 - i * 66), (60, -40 - i * 66), w=12, ink="#b98a57")
@prop
def raccoon(d, t, crown=False, **_):
    d.blob([(110, -40), (210, -90), (250, -170), (215, -190), (160, -120), (90, -80)], "#6d6d7b"); d.l((190, -140), (228, -120), w=12); d.l((212, -178), (248, -160), w=12)
    d.blob([(-90, -20), (-100, -120), (0, -160), (110, -110), (120, -10), (0, 6)], "#8b8b9a")
    for s in (-1, 1): d.c(s * 58 - 30, -262, 26, "#6d6d7b")
    d.blob([(-130, -190), (-90, -262), (-30, -272), (30, -262), (70, -190), (20, -132), (-30, -120), (-80, -132)], "#b4b4c0")
    d.blob([(-124, -196), (-60, -226), (0, -226), (64, -196), (20, -164), (-30, -186), (-80, -164)], "#2b2b35", 0)
    bl = t % 2.8 < .12
    for s in (-1, 1): d.c(-30 + s * 38, -196, 11, "#ffffff", 0, ry=2 if bl else 11); d.c(-30 + s * 38, -196, 5, INK, 0, ry=1 if bl else 5)
    d.c(-30, -160, 11, INK, 0); d.arc(-30, -156, 16, 20, 140, 5)
    if crown: d.p([(-80, -270), (-86, -336), (-54, -304), (-30, -346), (-6, -304), (26, -336), (20, -270)], "#ffd23f")
@prop
def baby(d, t, **_): d.blob([(-64, 10), (-50, -40), (50, -40), (64, 10), (30, 62), (-30, 62)], "#a9d8f5", 6); d.c(0, -52, 40, FACE_WHITE, 6); d.c(-13, -54, 5, INK, 0); d.c(13, -54, 5, INK, 0); d.c(0, -38, 7, "#ef8fb0", 4); d.arc(6, -92, 10, 90, 200, 5)
@prop
def recycling(d, t, **_):
    for x, c in ((-60, "#8fd694"), (0, "#a9d8f5"), (55, "#f4b73f")): d.r(x - 18, -190, 36, 80, c, 10, 5)
    d.p([(-120, -130), (120, -130), (95, 0), (-95, 0)], "#2d6fb8"); d.text("RECYCLE", 0, -62, 42, maxw=180)
@prop
def mirror(d, t, **_): d.r(-190, -520, 380, 520, "#b98a57", 24); d.r(-165, -495, 330, 470, "#d6eef7", 14, 5); d.l((-130, -380), (-60, -460), w=8, ink="#ffffff"); d.l((-130, -320), (-20, -450), w=8, ink="#ffffff")
@prop
def car(d, t, c="#c96f4a", lambo=False, broken=False, truck=False, **_):
    if lambo:
        d.p([(-330, -60), (-300, -110), (-130, -130), (-20, -200), (120, -200), (300, -120), (330, -50)], c); d.p([(-90, -132), (-14, -184), (60, -184), (70, -132)], "#2b2b35", 5)
    elif truck:
        d.r(-330, -170, 660, 120, c, 14); d.p([(-60, -165), (-20, -270), (150, -270), (180, -165)], c); d.p([(0, -170), (20, -250), (130, -250), (150, -170)], "#bfe6f7", 5); d.l((-320, -170), (-60, -170), w=12)
    else:
        d.r(-300, -150, 600, 105, c, 40); d.blob([(-190, -146), (-130, -250), (90, -255), (180, -146)], c); d.p([(-140, -150), (-100, -226), (-20, -230), (-20, -150)], "#bfe6f7" if not broken else "#d5cdbb", 5); d.p([(6, -150), (6, -230), (76, -228), (130, -150)], "#bfe6f7", 5)
        if broken: d.l((-120, -210), (-30, -160), w=10, ink="#9aa3b5"); d.l((-30, -220), (-110, -160), w=10, ink="#9aa3b5"); smoke(d, t, -140)
    for x in (-190, 190): d.c(x, -46, 48, "#2b2b35"); d.c(x, -46, 20, "#c9c9d3", 5)
@prop
def bed(d, t, c="#6f8fd0", **_):
    d.r(-420, -290, 40, 290, "#8a5a3c", 10); d.r(-390, -140, 800, 100, "#ffffff", 16); d.r(390, -170, 34, 170, "#8a5a3c", 8); d.r(-370, -190, 190, 74, "#ffffff", 30)
    d.blob([(-170, -170), (60, -196), (390, -168), (404, -40), (-160, -40)], c)
@prop
def sleeper(d, t, face="sleep", hair="messy", hairc="#4a3022", c="#6f8fd0", hat=None, **_):
    d.r(-420, -290, 40, 290, "#8a5a3c", 10); d.r(-390, -140, 800, 100, "#ffffff", 16); d.r(390, -170, 34, 170, "#8a5a3c", 8); d.r(-380, -190, 210, 80, "#ffffff", 30)
    from .draw import _head
    with d.at(-160, -196, 1, rot=-80): _head(d, d.t, face, hair, hairc, 0, None, False, False, False, hat, False, False, 0)
    b = math.sin(t * 2) * 6; d.blob([(-150, -165), (60, -250 - b), (390, -178), (404, -40), (-160, -40)], c)
    if face == "sleep":
        for i in range(3): q = (t * .4 + i / 3) % 1; d.text("Z", -230 + q * 110 + i * 10, -300 - q * 180, 40 + 40 * q, "#ffffff", out=INK, ow=10, a=1 - q)
@prop
def couch(d, t, c="#c96f4a", **_): d.r(-250, -230, 500, 180, c, 34); d.r(-280, -160, 80, 150, c, 26); d.r(200, -160, 80, 150, c, 26); d.r(-205, -110, 410, 80, c, 16)
@prop
def chair(d, t, c="#8a5a3c", **_): d.r(-70, -270, 22, 270, c, 6); d.r(-70, -92, 150, 24, c, 6); d.r(56, -80, 20, 80, c, 4)
@prop
def desk(d, t, c="#9c6b45", w=640, **_): d.r(-w / 2 + 30, -170, 34, 170, c); d.r(w / 2 - 64, -170, 34, 170, c); d.r(-w / 2, -200, w, 40, c, 8)
@prop
def steps(d, t, n=6, c="#a87b52", **_):
    for i in range(n): d.r(-n * 45 + i * 90, -(i + 1) * 62, (n - i) * 90, (i + 1) * 62 if 0 else 62, c)
@prop
def sink(d, t, **_): d.r(-200, -200, 400, 200, "#c9d3df", 10); d.r(-230, -236, 460, 44, "#ffffff", 12); d.arc(0, -270, 50, 180, 180, 16)
@prop
def cloud(d, t, **_): d.blob([(-120, 20), (-130, -30), (-60, -60), (0, -90), (70, -60), (130, -30), (120, 20)], "#ffffff")
@prop
def boat(d, t, name="", **_):
    y = math.sin(t * 2) * 8
    with d.at(0, y): d.p([(-240, -80), (260, -80), (190, 10), (-190, 10)], "#ffffff"); d.r(-110, -170, 200, 92, "#bfe6f7", 14); d.text(name, 0, -34, 46, "#2d55b8", maxw=330)
    p = [(-330 + i * 33, 8 + math.sin(i + t * 4) * 8) for i in range(21)]; d.p(p + [(330, 70), (-330, 70)], "#6cc0ee")

# ───────── casino
@prop
def slot(d, t, spin=True, win=False, lone=False, **_):
    d.r(-130, -520, 260, 520, "#c8402f", 26); d.r(-110, -500, 220, 90, "#ffd23f", 16); d.text("777" if win else "LUCKY", 0, -455, 54, "#c8402f", maxw=190)
    d.r(-105, -385, 210, 130, "#ffffff", 8)
    sy = "7$*BAR".replace("BAR", "?")
    for i in range(3):
        x = -70 + i * 70; ch = "7" if win else sy[int(t * (9 + i * 2) + i) % 4] if spin else "7$?"[i]
        d.text(ch, x, -320, 72, ["#d8392f", "#2e9e5b", "#8a4fc0"][i]); 
        if i: d.l((x - 35, -385), (x - 35, -255), w=4)
    d.r(-105, -225, 210, 60, "#ffd23f", 10); 
    for i in range(3): d.c(-60 + i * 60, -195, 18, ["#4fbf60", "#58a6ff", "#ffffff"][(i + int(t * 4)) % 3], 5)
    d.r(-80, -120, 160, 60, "#2b2b35", 10); d.l((130, -330), (170, -330), (170, -430), w=14); d.c(170, -440, 22, "#ffd23f")
    if win or spin:
        for i in range(7): d.c(-110 + i * 37, -525, 9, "#fff3b0" if (i + int(t * 8)) % 2 else "#e5453a", 4)
@prop
def slotrow(d, t, n=5, gap=290, **_):
    for i in range(n):
        with d.at((i - (n - 1) / 2) * gap): slot(d, t + i * .7)
@prop
def roulette(d, t, spin=True, **_):
    d.c(0, 0, 270, "#8a5a3c", 10); a0 = t * 70 if spin else 0
    for i in range(38):
        a = i * 360 / 38 + a0; p = skia.Path(); p.moveTo(0, 0); p.arcTo(skia.Rect.MakeLTRB(-235, -235, 235, 235), a, 360 / 38 + .3, False); p.close()
        d.path(p, "#2e9e5b" if i in (0, 19) else "#d8392f" if i % 2 else "#23232c", w=0)
    d.c(0, 0, 235, None, 7); d.c(0, 0, 150, "#a8703f", 7); d.c(0, 0, 40, "#ffd23f", 7)
    for i in range(4): a = math.radians(i * 90 + a0); d.l((0, 0), (math.cos(a) * 90, math.sin(a) * 90), w=14, ink="#ffd23f")
    b = math.radians(-t * 190 if spin else 20); d.c(math.cos(b) * 205, math.sin(b) * 205, 14, "#ffffff", 5)
@prop
def table(d, t, c="#2e9e5b", w=900, text="", **_):
    d.r(-w / 2 + 120, -120, 60, 120, "#6b4632"); d.r(w / 2 - 180, -120, 60, 120, "#6b4632"); d.r(-w / 2, -210, w, 100, c, 50, 9); d.r(-w / 2, -140, w, 40, "#8a5a3c", 20)
    if text: d.text(text, 0, -176, 44, "#d6f2dc")
@prop
def camera(d, t, **_):
    d.r(-20, -160, 40, 70, "#9aa3b5")
    with d.at(0, -60, rot=math.sin(t * 1.2) * 22): d.r(-110, -44, 200, 88, "#e8e8ee", 14); d.c(98, 0, 34, "#23232c"); d.c(104, 0, 12, "#58a6ff", 0); d.c(-80, -20, 7, "#e5453a" if t % 1 < .5 else "#6a2a2a", 0)
@prop
def monitors(d, t, focus=None, rows=2, cols=4, **_):
    for r_ in range(rows):
        for c_ in range(cols):
            x = (c_ - (cols - 1) / 2) * 340; y = (r_ - (rows - 1) / 2) * 250; i = r_ * cols + c_ + 1
            f = focus == i
            d.r(x - 155, y - 110, 310, 220, "#23232c", 14, ink="#ffd23f" if f else INK, sw=14 if f else 7); d.r(x - 138, y - 94, 276, 188, "#3d6b73" if not f else "#4c8f7a", 4, 3)
            d.cv.save(); d.cv.clipRect(skia.Rect.MakeXYWH(x - 136, y - 92, 272, 184))
            rnd = random.Random(i)
            for k in range(3 if not f else 1):
                px = x + (rnd.uniform(-90, 90) + (math.sin(t * .6 + k + i) * 40)) * (0 if f else 1); s = 34 if f else 20
                d.c(px, y - 6, s, FACE_WHITE, 5); d.r(px - s * .8, y + s * .7, s * 1.6, 90, "#23232c" if f else ["#c8402f", "#58a6ff", "#f4b73f"][k], 12, 5)
                if f: d.r(px - 26, y - 18, 52, 14, INK, 4, 0); d.arc(px, y + 2, 13, 20, 140, 5)
            d.cv.restore(); d.text("CAM %d" % i, x - 126, y - 76, 26, "#b7ffcf", align="l")
@prop
def steak(d, t, **_):
    d.c(0, 20, 230, "#ffffff", 9, ry=90); d.c(0, 14, 170, "#eef2f6", 4, ry=62); d.blob([(-120, 10), (-90, -50), (0, -62), (100, -44), (130, 10), (50, 40), (-60, 44)], "#9c4a35"); d.blob([(-70, 0), (-40, -34), (30, -38), (70, -10), (10, 14)], "#c56a50", 0); d.c(60, -8, 17, "#fff3d6", 5)
    for i in range(3): q = (t * .5 + i / 3) % 1; d.l((-60 + i * 60, -80 - q * 60), (-45 + i * 60, -105 - q * 60), (-60 + i * 60, -130 - q * 60), w=7, ink="#ffffff", a=1 - q)
@prop
def volcano(d, t, **_):
    d.p([(-330, 0), (-90, -380), (90, -380), (330, 0)], "#7a5a4c"); d.blob([(-90, -384), (90, -384), (70, -250), (30, -300), (0, -200), (-40, -300), (-70, -260)], "#ff7a2f")
    for i in range(12): q = (t * .8 + i / 12) % 1; a = (i * 2.4 % 2.4) - 1.2; d.c(math.sin(a) * 270 * q, -390 - 330 * q + 380 * q * q, 17 * (1.3 - q), "#ffb02f" if i % 2 else "#ff5a2f", 5)
@prop
def casinofront(d, t, name="THE GOLDEN GOOSE", **_):
    d.r(-560, -430, 1120, 430, "#7b3fa0"); d.p([(-620, -420), (0, -640), (620, -420)], "#ffd23f"); d.r(-430, -400, 860, 130, "#23232c", 20, 9); d.text(name, 0, -335, 84, "#ffd23f", maxw=800)
    for i in range(22): d.c(-425 + i * 40.5, -400, 10, "#fff3b0" if (i + int(t * 6)) % 2 else "#e5453a", 4); d.c(-425 + i * 40.5, -270, 10, "#fff3b0" if (i + int(t * 6)) % 2 == 0 else "#e5453a", 4)
    for x in (-420, -240, 200, 380): d.r(x - 20, -240, 60, 240, "#fff3d6")
    d.r(-110, -200, 220, 200, "#ffe9a8"); d.l((0, -200), (0, 0))
@prop
def crowd(d, t, n=9, w=1700, s=.72, seed=1, **_):
    rnd = random.Random(seed)
    for i in range(n):
        x = -w / 2 + (i + .5) * w / n + rnd.uniform(-20, 20)
        with d.at(x, rnd.uniform(-20, 20), s): person(d, t, rnd.choice(["cheer", "wave", "stand", "shrug", "up"]), rnd.choice(["grin", "smile", "happy"]), rnd.choice(["#c8402f", "#58a6ff", "#f4b73f", "#8a4fc0", "#4fbf60", "#ef8fb0"]), "#3a3a46", rnd.choice(["messy", "short", "long", "bun", "slick"]), rnd.choice(["#4a3022", "#23232c", "#c98f3f", "#a8503c"]), phase=i * .9)
@prop
def buffet(d, t, **_):
    d.r(-420, -170, 840, 170, "#c8402f", 10)
    for i, c in enumerate(["#ffd23f", "#8fd694", "#e58f5a", "#f7a6b8", "#c98f3f"]): d.c(-320 + i * 160, -175, 68, "#c9d3df", ry=26); d.blob([(-370 + i * 160, -180), (-320 + i * 160, -240), (-270 + i * 160, -180)], c)
@prop
def plates(d, t, n=9, **_):
    for i in range(n): d.c(math.sin(i * 2.1) * 9, -14 - i * 21, 90, "#ffffff", 6, ry=20)
@prop
def safe(d, t, **_): d.r(-200, -400, 400, 400, "#6d7488", 20, 10); d.r(-165, -365, 330, 330, "#8b93a8", 12); d.c(0, -200, 70, "#c9d3df", 9); [d.l((0, -200), (math.cos(a + t) * 90, -200 + math.sin(a + t) * 90), w=12) for a in (0, 2.09, 4.19)]
@prop
def stop(d, t, **_):
    d.p([(math.cos(math.radians(22.5 + i * 45)) * 150, math.sin(math.radians(22.5 + i * 45)) * 150) for i in range(8)], "#d8392f", 10); d.text("STOP", 0, 0, 92)
@prop
def sunrise(d, t, **_): d.c(0, 60 - min(t, 6) * 14, 150, "#ffd23f", 8)
@prop
def scale_(d, t, **_): pass

# ───────── billionaire
@prop
def jet(d, t, c="#ffffff", **_):
    with d.at(0, math.sin(t * 1.5) * 14, rot=-3):
        d.p([(-40, 20), (-190, 170), (-110, 170), (120, 30)], "#c9d3df"); d.blob([(-420, -20), (-300, -80), (200, -90), (420, -30), (460, 10), (380, 50), (-280, 60)], c)
        d.p([(-400, -40), (-470, -210), (-380, -210), (-270, -70)], "#8a4fc0"); d.r(-330, -120, 150, 54, "#c9d3df", 26)
        for i in range(6): d.r(-130 + i * 72, -50, 40, 44, "#58a6ff", 16, 5)
        d.p([(330, -56), (400, -40), (420, -14), (330, -18)], "#2b2b35", 5)
@prop
def lobster(d, t, hat=None, small=False, **_):
    w = math.sin(t * 5) * 6
    for s in (-1, 1):
        d.l((s * 40, -10), (s * 110, -60), (s * 120, -120 + w * s), w=22); d.l((s * 40, -10), (s * 110, -60), (s * 120, -120 + w * s), w=11, ink="#d8392f")
        d.blob([(s * 100, -110 + w * s), (s * 92, -180 + w * s), (s * 128, -160 + w * s), (s * 150, -200 + w * s), (s * 172, -140 + w * s), (s * 140, -100 + w * s)], "#e5453a")
        for k in range(3): d.l((s * 44, 24 + k * 26), (s * 92, 40 + k * 26 + w), w=9, ink="#a82a22")
        d.l((s * 14, -76), (s * 50, -180, )[0:2], (s * 84 + w, -250), w=6, ink="#a82a22")
    d.blob([(0, -86), (48, -50), (52, 30), (34, 110), (0, 126), (-34, 110), (-52, 30), (-48, -50)], "#e5453a")
    for k in range(3): d.arc(0, 40 + k * 26, 38, 20, 140, 5)
    for k in (-1, 0, 1): d.blob([(k * 26 - 14, 124), (k * 34 - 16, 168), (k * 34 + 16, 168), (k * 26 + 14, 124)], "#d8392f", 6)
    for s in (-1, 1): d.c(s * 20, -62, 14, "#ffffff", 5); d.c(s * 20 + math.sin(t) * 3, -62, 6, INK, 0)
    d.arc(0, -38, 13, 20, 140, 5)
    if hat == "party": d.p([(-26, -84), (26, -84), (4, -156)], "#58a6ff"); d.c(4, -158, 9, "#ffd23f", 5)
@prop
def tank(d, t, w=460, h=330, **_):
    d.r(-w / 2, -h, w, h, "#a9e2f5", 14, 10); d.r(-w / 2 + 8, -42, w - 16, 36, "#ecd9a0", 6, 0)
    for i in range(6): q = (t * .5 + i * .17) % 1; d.c(-w / 2 + 40 + i * 70 % (w - 60), -50 - q * (h - 80), 9, "#ffffff", 4)
    with d.at(0, -h * .42, .85): lobster(d, t)
@prop
def sandwich(d, t, bite=False, **_):
    d.cv.save()
    if bite:
        q = skia.Path(); [q.addCircle(x, y, 44) for x, y in ((190, -84), (206, -10), (186, 62))]; d.cv.clipPath(q, skia.ClipOp.kDifference, True)
    d.r(-170, 20, 340, 60, "#d9a35b", 24); d.r(-184, -6, 368, 30, "#c8402f", 10); d.blob([(-196, -4), (-120, -30), (0, -14), (110, -34), (196, -6), (90, 8), (-90, 10)], "#6fc06f"); d.blob([(-176, -26), (-140, -110), (0, -136), (140, -110), (176, -26)], "#e0ad66")
    d.cv.restore()
@prop
def plant(d, t, dead=False, plastic=False, **_):
    g = "#9a8a5a" if dead else "#4fbf60"
    for a in (-50, -22, 8, 36, 60):
        r = math.radians(a * (1.5 if dead else 1)); x = math.sin(r) * 170; y = -120 - math.cos(r) * 170 * (.55 if dead else 1); d.l((0, -120), (x * .5, y * .75), (x, y), w=9, ink=g)
        with d.at(x, y, rot=a * (2.6 if dead else 1)): d.blob([(0, 20), (-24, -16), (0, -56), (24, -16)], g, 5)
    d.p([(-80, -130), (80, -130), (58, 0), (-58, 0)], "#c96f4a")
    if plastic: PROPS["label"](d, t, "100% PLASTIC", 30) if 0 else d.text("PLASTIC", 0, -66, 32, maxw=120)
@prop
def cake(d, t, lit=True, **_):
    d.r(-150, -120, 300, 120, "#f7a6b8", 12); d.r(-150, -130, 300, 40, "#ffffff", 16); d.r(-190, -8, 380, 18, "#c9d3df", 9)
    for i in range(4):
        x = -90 + i * 60; d.r(x - 7, -180, 14, 52, ["#58a6ff", "#ffd23f", "#8fd694", "#8a4fc0"][i], 3, 5)
        if lit: d.blob([(x - 11, -190), (x + math.sin(t * 9 + i) * 5, -228), (x + 11, -190), (x, -180)], "#ffb02f", 4)
@prop
def coffee(d, t, temp="", **_):
    d.r(-80, -150, 160, 150, "#ffffff", 20); d.arc(86, -80, 36, -90, 180, 14)
    for i in range(3): q = (t * .5 + i / 3) % 1; d.l((-40 + i * 40, -170 - q * 60), (-26 + i * 40, -196 - q * 60), (-40 + i * 40, -222 - q * 60), w=7, ink="#8b8b9a", a=1 - q)
    if temp: PROPS["big"](d, t, temp, 90, "#ff7a4f") if 0 else d.text(temp, 0, -76, 46, "#c8402f", maxw=130)
@prop
def socks(d, t, **_):
    for x in (-70, 60): d.p([(x - 34, -120), (x + 34, -120), (x + 34, 10), (x + 90, 40), (x + 80, 84), (x - 20, 80), (x - 34, 40)], "#8a4fc0"); d.r(x - 38, -130, 76, 28, "#ffd23f", 6)
@prop
def shower(d, t, **_):
    d.r(-180, -560, 360, 560, "#dff3fa", 10, 10); d.l((-140, -560), (-140, -480), (0, -480), w=16); d.r(-70, -480, 140, 26, "#ffd23f", 10)
    for i in range(14): q = (t * 1.7 + i * .37) % 1; x = -60 + i * 9.5; d.l((x, -440 + q * 380), (x, -410 + q * 380), w=6, ink="#6cc0ee")
@prop
def castle(d, t, **_):
    d.r(-260, -330, 520, 330, "#b9b9c9")
    for x in (-300, 0, 300): d.r(x - 70, -470, 140, 470, "#a9a9bb"); d.p([(x - 90, -466), (x + 90, -466), (x, -620)], "#8a4fc0"); d.r(x - 18, -380, 36, 70, "#ffe9a8", 18)
    d.r(-50, -140, 100, 140, "#6b4632", 40)
@prop
def painting(d, t, **_):
    d.r(-210, -160, 420, 320, "#ffd23f", 8, 9); d.r(-175, -125, 350, 250, "#8fd3f4", 0, 5); d.blob([(-160, 110), (-90, 10), (0, 70), (70, -20), (165, 110)], "#4fbf60"); d.c(90, -70, 34, "#ff7a4f", 5); d.c(-60, -50, 30, "#8a4fc0", 5)
@prop
def soup(d, t, **_): d.r(-75, -190, 150, 190, "#c8402f", 14); d.r(-75, -130, 150, 80, "#ffffff", 0, 6); d.text("SOUP", 0, -90, 50, "#c8402f"); d.r(-80, -200, 160, 24, "#c9d3df", 8)
@prop
def cardreader(d, t, **_): d.r(-90, -150, 180, 300, "#3a3a46", 20); d.r(-68, -124, 136, 84, "#ffb0a8" if t % .8 < .5 else "#e5453a", 6, 5); d.text("DECLINED", 0, -82, 34, INK, maxw=124); [d.r(-62 + (i % 3) * 44, -14 + i // 3 * 40, 34, 28, "#c9c9d3", 6, 4) for i in range(9)]
@prop
def arch(d, t, **_):
    for s in (-1, 1): d.l((s * 230, 0), (s * 230, -430), w=22, ink="#ffffff")
    for i in range(15): a = math.pi * i / 14; d.c(-math.cos(a) * 230, -430 - math.sin(a) * 160, 34, ["#f7a6b8", "#ffffff", "#ef5d8f"][i % 3], 5)
@prop
def shark(d, t, **_):
    with d.at(math.sin(t * 2) * 14): d.p([(-10, -76), (60, -180), (90, -64)], "#7f93ad"); d.blob([(-270, 0), (-120, -76), (110, -76), (250, -10), (120, 60), (-120, 50)], "#93a8c4"); d.p([(-250, 0), (-350, -90), (-310, 0), (-350, 80)], "#93a8c4"); d.c(150, -26, 10, INK, 0); d.p([(110, 24), (130, 44), (150, 22), (170, 40), (190, 14)], None, 6, close=False)
@prop
def snow(d, t, n=60, **_):
    rnd = random.Random(4)
    for i in range(n): d.c(rnd.uniform(-960, 960) + math.sin(t + i) * 20, (rnd.uniform(0, 1080) + t * 150 * rnd.uniform(.6, 1.3)) % 1080 - 540, rnd.uniform(6, 14), "#ffffff", 3)
@prop
def globe(d, t, **_): d.c(0, 0, 200, "#6cc0ee", 9); d.blob([(-120, -90), (-30, -130), (20, -60), (-40, 20), (-90, 90), (-130, 10)], "#4fbf60"); d.blob([(60, -20), (130, -50), (150, 30), (90, 90)], "#4fbf60")
@prop
def confetti(d, t, n=50, **_):
    rnd = random.Random(8)
    for i in range(n):
        with d.at(rnd.uniform(-960, 960), (rnd.uniform(0, 1100) + t * 260 * rnd.uniform(.7, 1.3)) % 1100 - 550, rot=t * 200 + i * 40): d.r(-9, -5, 18, 10, ["#ffd23f", "#ef5d8f", "#58a6ff", "#8fd694"][i % 4], 0, 0)
@prop
def photo(d, t, **_):
    """selfie: Preston, his mum and Kevin"""
    d.r(-330, -260, 660, 520, "#ffffff", 8); d.r(-300, -232, 600, 410, "#f7d9a8", 0, 5)
    d.cv.save(); d.cv.clipRect(skia.Rect.MakeXYWH(-298, -230, 596, 406))
    with d.at(-140, 330, 1): person(d, t, "stand", "grin", "#e8e8ee", hair="slick", hairc="#9a9aac", hat="party")
    with d.at(35, 350, .95): person(d, t, "stand", "happy", "#8a4fc0", hair="bun", hairc="#e8e8ee", hat="party", old=True, glasses=True)
    with d.at(225, 70, .8): lobster(d, t, hat="party")
    d.cv.restore()
@prop
def subscribe(d, t, **_):
    k = 1 + .05 * math.sin(t * 6)
    with d.at(s=k): d.r(-300, -75, 600, 150, "#e5322b", 40, 10); d.text("SUBSCRIBE", 0, 0, 96)
@prop
def nextup(d, t, title="", c="#7b3fa0", **_):
    d.r(-320, -180, 640, 360, c, 18, 10); d.text("NEXT", 0, -110, 50, "#ffd23f", out=INK, ow=12); d.text(title, 0, 30, 74, out=INK, ow=18, maxw=580)

# ───────── small extras
@prop
def blob_mold(d, t, **_):
    d.blob([(-200, -40), (-140, -160), (0, -190), (150, -150), (210, 0), (130, 150), (-20, 180), (-170, 120)], "#4f7a4a")
    for x, y, r in ((-90, -70, 34), (60, -90, 44), (110, 50, 30), (-60, 80, 38), (10, 10, 24)): d.c(x, y, r, "#7fb06a", 5)
    for s in (-1, 1): d.c(s * 40, -20, 12, INK, 0)
    d.arc(0, 10, 28, 20, 140, 7)
@prop
def crownp(d, t, **_): d.p([(-60, 0), (-70, -80), (-32, -44), (0, -96), (32, -44), (70, -80), (60, 0)], "#ffe278")
@prop
def flatpanel(d, t, c="#6d7488", **_): d.r(-460, -900, 1100, 1800, c, 0, 12)
@prop
def tally(d, t, n=4, text="SICK AUNTS", **_):
    d.r(-230, -140, 460, 280, "#2e5e4e", 12, 12, "#8a5a3c"); d.text(text, 0, -84, 50)
    for i in range(n):
        if t > i * .25: d.l((-105 + i * 70, -20), (-112 + i * 70, 95), w=13, ink="#ffffff")
@prop
def paperbag(d, t, **_): k = 1 + .14 * math.sin(t * 7); d.blob([(-55 * k, -40), (0, -66), (55 * k, -40), (60 * k, 60), (0, 78), (-60 * k, 60)], "#c99a62")
@prop
def magnifier(d, t, **_): d.l((60, 60), (160, 170), w=40); d.l((60, 60), (160, 170), w=24, ink="#8a5a3c"); d.c(0, 0, 90, None, 22); d.c(0, 0, 90, "#ffffff", 0, a=.3); d.c(0, 0, 90, None, 9, "#c9d3df")
@prop
def windowp(d, t, **_): d.r(-140, -130, 280, 260, "#a9e2f5", 6, 10); d.l((0, -130), (0, 130)); d.l((-140, 0), (140, 0))
@prop
def notes(d, t, **_):
    for i in range(9):
        x = -760 + i * 190; y = math.sin(t * 3 + i) * 50; c = ["#ffd23f", "#ef5d8f", "#58a6ff"][i % 3]
        d.l((x + 24, y), (x + 24, y - 100), (x + 70, y - 80), w=20); d.l((x + 24, y), (x + 24, y - 100), (x + 70, y - 80), w=9, ink=c); d.c(x, y, 28, c, ry=21)
@prop
def slotoff(d, t, **_):
    d.r(-130, -520, 260, 520, "#5a4a4e", 26); d.r(-110, -500, 220, 90, "#6d6d62", 16); d.r(-105, -385, 210, 130, "#2b2b35", 8); d.r(-105, -225, 210, 60, "#6d6d62", 10); d.r(-80, -120, 160, 60, "#2b2b35", 10)
    d.l((130, -330), (170, -330), (170, -430), w=14); d.c(170, -440, 22, "#6d6d62")
@prop
def jetseat(d, t, **_): d.r(-130, -330, 90, 290, "#f1e6d2", 34); d.r(-120, -150, 250, 80, "#f1e6d2", 26); d.r(-60, -215, 170, 34, "#d3bf9d", 14); d.r(-40, -72, 90, 72, "#9a9aac", 6)
@prop
def heart(d, t, **_):
    with d.at(s=1 + .1 * math.sin(t * 9)): d.blob([(0, 80), (-90, -10), (-70, -80), (-20, -76), (0, -44), (20, -76), (70, -80), (90, -10)], "#ef5d8f")
@prop
def submarine(d, t, **_):
    d.r(-40, -170, 110, 90, "#ffd23f", 14); d.l((40, -170), (40, -230), (80, -230), w=14); d.c(0, -30, 240, "#ffd23f", ry=78)
    for x in (-110, 0, 110): d.c(x, -30, 32, "#a9e2f5")
    d.p([(-230, -30), (-300, -90), (-300, 30)], "#e0a920")
@prop
def tallyn(d, t, text="CALLS", top_n=63, **_): d.r(-230, -160, 460, 320, "#2e5e4e", 12, 12, "#8a5a3c"); d.text(text, 0, -98, 60); d.text(str(min(top_n, int(t * 11))), 0, 40, 170, "#ffd23f")
@prop
def mailbox(d, t, n=3, **_):
    d.r(-16, -260, 32, 260, "#8a5a3c"); d.r(-130, -400, 260, 150, "#5b8fd6", 60); d.r(-130, -330, 90, 80, "#3f6fb0", 8, 5); d.r(120, -440, 14, 90, "#e5453a", 3, 5); d.r(120, -440, 60, 34, "#e5453a", 3, 5)
    for i in range(n):
        if t > i * .5:
            with d.at(-150 - i * 26, -330 - i * 34, .42, rot=-14 + i * 11): PROPS["envelope"](d, t, ["#ffffff", "#ffe98a", "#ffd0c8"][i % 3])
@prop
def grill(d, t, **_):
    for x in (-70, 70): d.l((x, -140), (x * 1.3, 0), w=14)
    d.arc(0, -200, 120, 0, 180, 9, fill="#2b2b35"); d.r(-130, -216, 260, 22, "#9aa3b5", 6)
    for x in (-60, 10, 70): d.blob([(x - 34, -222), (x, -246), (x + 34, -222), (x, -214)], "#9c4a35", 5)
    smoke(d, t, -250)
@prop
def versus(d, t, year="", a=("BARB", "$0"), b=("RITA", "$0"), win=None, **_):
    if year: d.r(-190, -270, 380, 110, INK, 20, 0); d.text(year, 0, -215, 76, "#ffd23f")
    for i, ((n, v), c) in enumerate(((a, "#3f7fd6"), (b, "#e2577e"))):
        x = -330 + i * 660
        if win == i: d.r(x - 315, -145, 630, 340, "#ffd23f", 30, 0)
        d.r(x - 290, -120, 580, 290, "#fffdf2", 22); d.r(x - 290, -120, 580, 96, c, 22); d.text(n, x, -72, 66, "#ffffff"); d.text(v, x, 74, 118, INK, maxw=530)
@prop
def suitcase(d, t, c="#e2577e", **_):
    d.arc(0, -210, 44, 180, 180, 14); d.r(-130, -210, 260, 200, c, 18)
    for x in (-70, 70): d.r(x - 12, -210, 24, 200, "#ffd23f", 2, 5)
@prop
def ticket(d, t, nums="7 14 23 41 58", signed=False, **_):
    d.r(-230, -140, 460, 280, "#fff3b0", 14); d.r(-230, -140, 460, 76, "#e5453a", 14); d.text("MEGA LOTTO", 0, -102, 54)
    for i, n in enumerate(nums.split()): d.c(-168 + i * 84, 0, 36, "#ffffff", 6); d.text(n, -168 + i * 84, 0, 34, INK)
    d.l((-190, 100), (190, 100), w=4); d.text("sign here" if not signed else "Signed", -120 if not signed else 0, 78, 36 if not signed else 50, "#9aa3b5" if not signed else "#2d6fb8", big=False)
@prop
def candles(d, t, moves="", marks=(), title="BNNA", dur=2.0, w=900, h=520, lo=None, hi=None, gap=None, **_):
    """moves: space separated closes; the scale fits them unless lo/hi are given. gap: index left empty (an overnight jump). marks: (candle index, 'BUY'/'SELL'/other text, seconds it appears)"""
    cl = [float(x) for x in moves.split()]; n = len(cl) - 1; st = (w - 110) / n; lo = min(cl) if lo is None else lo; hi = max(cl) if hi is None else hi; Y = lambda v: h / 2 - 110 - (h - 290) * (v - lo) / (hi - lo); X = lambda i: -w / 2 + 55 + st * (i + .5)
    d.r(-w / 2, -h / 2, w, h, "#171a2b", 18); d.text(title, -w / 2 + 30, -h / 2 + 44, 46, "#ffd23f", align="l")
    k = min(1, t / dur) * n if dur else n
    for i in range(n):
        if k <= i: break
        if i == gap: continue
        a, b = cl[i], cl[i] + (cl[i + 1] - cl[i]) * min(1, k - i); c = "#4fbf60" if b >= a else "#e5453a"
        d.l((X(i), Y(max(a, b)) - 16), (X(i), Y(min(a, b)) + 16), w=6, ink=c); d.r(X(i) - st * .34, Y(max(a, b)), st * .68, max(8, abs(Y(a) - Y(b))), c, 3, 0)
    for i, txt, at in marks:
        if t > at:
            c = "#4fbf60" if txt == "BUY" else "#e5453a" if txt == "SELL" else "#ffd23f"; up = txt != "BUY"; y = (Y(cl[i]) + Y(cl[i + 1])) / 2 if i == gap else Y(cl[i + 1]) + (-62 if up else 72)
            d.r(X(i) - 62, y - 28, 124, 56, c, 12, 6); d.text(txt, X(i), y, 38, "#ffffff" if c != "#ffd23f" else INK, maxw=110)
@prop
def trio(d, t, head="", vals=("", "", ""), names=("ZIP", "DANA", "WALT"), win=None, size=96, **_):
    if head: w = d.tw(head, 72) + 80; d.r(-w / 2, -290, w, 110, INK, 20, 0); d.text(head, 0, -235, 72, "#ffd23f")
    for i, c in enumerate(("#e5453a", "#3f7fd6", "#2e9e5b")):
        x = (i - 1) * 500
        if win == i: d.r(x - 250, -145, 500, 340, "#ffd23f", 30, 0)
        d.r(x - 228, -122, 456, 294, "#fffdf2", 22); d.r(x - 228, -122, 456, 96, c, 22); d.text(names[i], x, -74, 62, "#ffffff", maxw=420); d.text(vals[i], x, 74, size, INK, maxw=410)
@prop
def banana(d, t, **_): d.p([(-110, -50), (-80, 20), (0, 60), (90, 30), (124, -30), (104, -40), (60, -6), (0, 4), (-54, -20), (-84, -62)], "#ffd23f"); d.r(-116, -74, 36, 22, "#6b4632", 4, 5)
@prop
def rod(d, t, **_):
    d.l((0, 0), (190, -250), w=11, ink="#8a5a3c"); b = math.sin(t * 3) * 8; d.l((190, -250), (250, -60), (250, 60 + b), w=3); d.c(250, 70 + b, 15, "#e5453a", 5)
@prop
def fish(d, t, c="#ff9f3f", **_):
    with d.at(rot=math.sin(t * 14) * 12): d.p([(50, 0), (100, -34), (100, 34)], c); d.blob([(-70, 0), (-20, -34), (40, -20), (60, 0), (40, 20), (-20, 34)], c); d.c(-34, -6, 6, INK, 0)
@prop
def tbill(d, t, face="$10,000", price="", term="13 WEEKS", **_):
    d.r(-300, -170, 600, 340, "#dff3dc", 14, 9); d.r(-276, -146, 552, 292, None, 8, 4); d.text("U.S. TREASURY BILL", 0, -104, 46, "#2e6b3f", maxw=500); d.text(face, 0, -4, 120, INK, maxw=500)
    d.text(f"you pay {price}" if price else term, 0, 104, 54, "#2e6b3f", big=False)
@prop
def rungs(d, t, keys=((0, 0), (6, 12)), rows=3, pay="$110", **_):
    """keys: (seconds, months elapsed) pairs, eased linearly. A year of overlapping 13-week bills, one row per bill; a tag marks each month one matures."""
    M = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split(); w = 140; x0 = -6 * w; k = keys[-1][1]
    for (t0, k0), (t1, k1) in zip(keys, keys[1:]):
        if t < t1: k = k0 + (k1 - k0) * max(0, t - t0) / (t1 - t0); break
    d.r(x0 - 30, -290, 12 * w + 60, 600, "#171a2b", 20)
    for m, n in enumerate(M): d.text(n, x0 + (m + .5) * w, -240, 46, "#ffd23f" if m < k else "#6d7488")
    for r, c in enumerate(("#ff7a70", "#7db4ff", "#7fe08f")[:rows]):
        y = -130 + r * 125
        for s in range(r, 12, 3):
            if k > s: d.r(x0 + s * w + 6, y - 38, max(20, min(3, k - s, 12 - s) * w - 12), 76, c, 12, 6)
        for s in range(r + 3, 12, 3):
            if k > s + .3: d.text(pay, x0 + (s + .5) * w, 258, 58, "#5fd06f", maxw=132); d.p([(x0 + (s + .5) * w - 16, 205), (x0 + (s + .5) * w + 16, 205), (x0 + (s + .5) * w, 226)], c, 4)
@prop
def bus(d, t, text="13 WEEKS", c="#ffd23f", **_):
    d.r(-300, -280, 600, 240, c, 28, 9); d.r(-276, -368 + 104, 430, 88, "#a9e2f5", 10, 6); [d.l((x, -264), (x, -176), w=6) for x in (-168, -60, 48)]; d.r(182, -256, 92, 200, "#a9e2f5", 8, 6)
    d.text(text, -62, -110, 76, INK, maxw=420)
    for x in (-180, 130): d.c(x, -38, 42, "#23232c"); d.c(x, -38, 17, "#c9c9d3", 4)
