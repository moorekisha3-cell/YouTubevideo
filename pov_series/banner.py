#!/usr/bin/env python3
"""Render the 2560x1440 YouTube channel banner: python3 pov_series/banner.py [out.png]
Units are 1920x1080. YouTube shows everything on TV, y 381-699 on desktop, and x 380-1540 of that strip on phones."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
from engine.draw import D, W, H, INK
from engine.props import PROPS
from engine.bgs import BGS
from videos import broke_landlord as L, casino_owner as C, billionaires_assistant as A, tbill_ladder as B, three_traders as T
out = sys.argv[1] if len(sys.argv) > 1 else "pov_series/thumbnails/channel_banner.png"
s = skia.Surface(2560, 1440); c = s.getCanvas(); c.scale(2560 / W, 2560 / W); d = D(c); d.seed = 3; d.t = 1.0
def put(k, x, y, sc, flip=False, rot=0, **kw):
    with d.at(x, y, sc, rot, sx=-sc if flip else None): PROPS[k](d, 2.0, **({"clock": 1.0, "mirrored": flip} if k == "person" else {}), **kw)
BGS["flat"](d, 1.0, c="#2d6fb8", rays=True)
d.c(1640, 170, 90, "#ffd23f")
for x, y, k in ((260, 170, 1.0), (800, 110, .8), (1290, 230, .9)): put("cloud", x, y, k)
for x, y, r in ((520, 250, -18), (1010, 250, 14), (1480, 300, -12), (110, 320, 20), (1810, 320, -20)): put("bill", x, y, .6, rot=r)
d.r(-50, 655, W + 100, 600, "#4fae5b", 0, 8)
# desktop strip, outside the phone area
put("person", 75, 690, .50, pose="shrug", face="worried", **L.YOU)
put("person", 205, 690, .50, pose="hips", face="sly", **C.YOU)
put("person", 325, 690, .50, pose="cross", face="tired", **A.YOU)
put("person", 1605, 690, .50, pose="hips", face="grin", **T.ZIP)
put("person", 1720, 690, .50, pose="hips", face="smile", **T.DANA)
put("person", 1845, 690, .50, pose="wave", face="happy", **T.WALT)
# phone area
put("person", 500, 692, .53, pose="wave", face="grin", **B.BARB)
put("person", 1425, 692, .53, pose="shrug", face="grin", **B.DEREK)
d.text("RETIREMENT", 960, 440, 104, "#ffffff", out=INK, ow=24)
d.text("WEALTH 101", 960, 542, 126, "#ffd23f", out=INK, ow=28)
d.r(960 - 385, 612, 770, 66, "#fff3b0", 14, 6); d.text("Money, explained by stick figures", 960, 645, 46, INK, big=False, maxw=730)
# TV only
put("house", 230, 1000, .42, units=1); put("safe", 540, 1000, .55); put("cash", 800, 1000, 1.0, n=7); put("cash", 1035, 1000, 1.0, n=4); put("raccoon", 1290, 1000, .72, crown=True); put("boat", 1670, 970, .7, name="S.S. WRITE-OFF")
s.makeImageSnapshot().save(out, skia.kPNG)
