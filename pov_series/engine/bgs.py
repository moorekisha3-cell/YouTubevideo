"""Backgrounds: f(d, t, **kw) painting the full 1920x1080 frame."""
import math, random
import skia
from .draw import W, H, INK, col
from .props import PROPS

BGS = {}
def bg(f): BGS[f.__name__] = f; return f
def _fill(d, c): d.cv.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), d.fillp(c, wob=False))
def _floor(d, c, y=790): d.r(-300, y, W + 600, 700, c, 0, 8)
def _window(d, x, y, night, s=1):
    with d.at(x, y, s):
        d.r(-150, -130, 300, 260, "#26315e" if night else "#a9e2f5", 6, 9)
        if night: d.c(70, -60, 30, "#fff3b0", 5); [d.c(a, b, 4, "#ffffff", 0) for a, b in ((-90, -70), (-30, -20), (-100, 40), (20, 60))]
        else: d.blob([(-90, -20), (-60, -60), (0, -50), (30, -20), (-30, -6)], "#ffffff", 4)
        d.l((0, -130), (0, 130)); d.l((-150, 0), (150, 0))

@bg
def room(d, t, wall="#f3d9b1", floor="#b98a57", win=None, night=False, stripes=False, dark=0, x=1500, art=False, **_):
    _fill(d, wall)
    if stripes:
        for i in range(-2, 26): d.r(i * 90, -300, 40, 1090, "#ffffff", 0, 0, a=.13)
    _floor(d, floor); d.r(-300, 770, W + 600, 24, "#ffffff", 0, 6)
    if win or night: _window(d, x, 330, night)
    if art:
        with d.at(420, 300, .7): PROPS["painting"](d, t)
@bg
def flat(d, t, c="#58a6ff", rays=False, dots=False, **_):
    _fill(d, c)
    if rays:
        for i in range(16):
            a = i * math.pi / 8 + t * .12; p = [(960, 540), (960 + math.cos(a) * 1700, 540 + math.sin(a) * 1700), (960 + math.cos(a + .19) * 1700, 540 + math.sin(a + .19) * 1700)]; d.p(p, "#ffffff", 0, a=.16)
    if dots:
        for i in range(-1, 21):
            for j in range(-1, 12): d.c(i * 100 + (j % 2) * 50, j * 100, 9, "#ffffff", 0, a=.16)
@bg
def outdoor(d, t, sky="#9fdcf5", ground="#8ccf7e", night=False, road=False, homes=False, **_):
    _fill(d, "#2a3466" if night else sky)
    if night:
        d.c(1600, 190, 80, "#fff3b0"); rnd = random.Random(1); [d.c(rnd.uniform(0, W), rnd.uniform(0, 600), 4, "#ffffff", 0) for _i in range(50)]
    else:
        d.c(1690, 170, 85, "#ffd23f")
        for i, y in ((0, 190), (1, 290), (2, 150)):
            with d.at((300 + i * 640 + t * 14) % 2300 - 150, y, 1.1): PROPS["cloud"](d, t)
    if homes:
        for i in range(6):
            with d.at(120 + i * 340, 800, .42): PROPS["house"](d, t, ["#e58f5a", "#bcd5a0", "#d3b3e0", "#f3d9b1"][i % 4])
    d.r(-300, 790, W + 600, 700, "#48683f" if night and ground == "#8ccf7e" else ground, 0, 8)
    if road: d.r(-300, 880, W + 600, 220, "#6d6d7b", 0, 8); [d.r(-300 + i * 240, 980, 120, 16, "#fff3b0", 0, 0) for i in range(11)]
@bg
def bath(d, t, **_):
    _fill(d, "#c9ecec")
    for i in range(-3, 24): d.l((i * 100, -300), (i * 100, 790), w=3, ink="#ffffff")
    for j in range(-3, 8): d.l((-300, j * 100), (2220, j * 100), w=3, ink="#ffffff")
    _floor(d, "#8fb0b8")
@bg
def basement(d, t, **_):
    _fill(d, "#59596a")
    for j in range(-2, 10):
        for i in range(-2, 14): d.r(i * 180 + (j % 2) * 90, j * 88, 172, 80, "#66667a", 4, 3, "#4a4a59")
    _floor(d, "#454552"); d.l((960, -300), (960, 120), w=6); d.c(960, 150, 34, "#ffe9a8"); d.c(960, 160, 330, "#ffe9a8", 0, a=.13)
    d.r(-300, 210, W + 600, 40, "#9aa3b5"); d.r(300, 210, 44, 580, "#9aa3b5")
@bg
def store(d, t, name="HARDWARE", **_):
    _fill(d, "#f0c987"); _floor(d, "#c9c9d3")
    for i in range(4):
        for j in range(3):
            d.r(60 + i * 470, 250 + j * 175, 400, 18, "#8a5a3c")
            for k in range(6): h = 50 + (i * 7 + j * 5 + k * 11) % 60; d.r(76 + i * 470 + k * 63, 250 + j * 175 - h, 46, h, ["#c8402f", "#58a6ff", "#4fbf60", "#f4b73f", "#8a4fc0"][(i + j * 2 + k) % 5], 6, 5)
    d.r(610, 20, 700, 110, "#c8402f", 14); d.text(name, 960, 76, 74, maxw=660)
@bg
def casino(d, t, slots=True, c="#5a2a6e", **_):
    _fill(d, c)
    for i in range(12): d.r(i * 180 - 60, -300, 80, 1090, "#ffffff", 0, 0, a=.05)
    for i in range(27): d.c(i * 76, 70 + 26 * abs(math.sin(i * .6)), 13, "#fff3b0" if (i + int(t * 5)) % 3 else "#ff9f3f", 4)
    _floor(d, "#8c2f45")
    for i in range(-1, 14):
        for j in range(3): d.c(i * 160 + (j % 2) * 80, 850 + j * 95, 34, "#d8a13f", 0, a=.55, ry=16); d.c(i * 160 + (j % 2) * 80, 850 + j * 95, 15, "#3f7f7a", 0, ry=7)
    if slots:
        for i in range(8):
            with d.at(100 + i * 250, 800, .72): PROPS["slot"](d, t + i)
@bg
def office(d, t, night=False, rich=False, **_):
    _fill(d, "#dfe6ee" if not rich else "#e9dcc6"); 
    for x in range(3): 
        d.r(80 + x * 620, 80, 540, 560, "#26315e" if night else "#a9e2f5", 0, 10)
        for k in range(6): h = 120 + (x * 5 + k * 7) % 9 * 35; d.r(92 + x * 620 + k * 87, 640 - h, 78, h - 4, "#1c2547" if night else "#7fb4d0", 0, 4); [d.r(106 + x * 620 + k * 87, 640 - h + 22 + q * 48, 16, 18, "#ffe9a8" if night else "#d6f0fa", 0, 0) for q in range(max(1, h // 60))]
    _floor(d, "#8b93a8" if not rich else "#a8703f")
@bg
def security(d, t, focus=9, **_):
    _fill(d, "#23304a"); 
    with d.at(960, 330, 1.12): PROPS["monitors"](d, t, focus, 2, 5)
    _floor(d, "#1a2236", 830)
@bg
def cabin(d, t, night=True, **_):
    _fill(d, "#efe3cf"); 
    for i in range(7):
        x = 60 + i * 300; d.r(x, 210, 170, 230, "#26315e" if night else "#a9e2f5", 80, 10)
        if night: d.c(x + 60 + i * 9, 290, 4, "#ffffff", 0); d.c(x + 110, 350, 4, "#ffffff", 0)
        else: d.blob([(x + 30, 400), (x + 60, 360), (x + 120, 360), (x + 145, 400)], "#ffffff", 0)
    d.r(-300, 90, W + 600, 50, "#d3bf9d"); d.r(-300, 520, W + 600, 30, "#d3bf9d"); _floor(d, "#8a4a4a")
@bg
def sky(d, t, night=False, **_):
    _fill(d, "#2a3466" if night else "#8fd3f4")
    if night: d.c(1560, 210, 90, "#fff3b0"); rnd = random.Random(1); [d.c((rnd.uniform(0, W) - t * 30) % W, rnd.uniform(0, H), 5, "#ffffff", 0) for _i in range(60)]
    for i in range(6):
        with d.at((i * 420 - t * (90 + i % 3 * 40)) % 2500 - 250, 180 + (i * 317) % 780, 1.1 + (i % 3) * .3): PROPS["cloud"](d, t)
@bg
def stair(d, t, **_): 
    _fill(d, "#b9c0b4"); _floor(d, "#8d9488")
    for i in range(9): d.r(900 + i * 130, 790 - (i + 1) * 74, 1300, 74, "#a2a99c")
@bg
def street(d, t, night=True, **_):
    _fill(d, "#2a3466" if night else "#9fdcf5")
    for i in range(12): h = 260 + (i * 7 % 5) * 95; d.r(i * 175 - 40, 790 - h, 160, h, "#1c2547" if night else "#7fb4d0"); [d.r(i * 175 - 14 + q % 3 * 42, 790 - h + 30 + q // 3 * 60, 22, 30, "#ffe9a8" if (q + i) % 3 else "#3a4570", 0, 0) for q in range(12)]
    _floor(d, "#4a4f66" if night else "#a9a9bb")
