#!/usr/bin/env python3
"""Render the 800x800 channel profile photo (YouTube crops it to a circle): python3 pov_series/avatar.py [out.png]"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
from engine.draw import D
from engine.props import PROPS
from videos import tbill_ladder as B
out = sys.argv[1] if len(sys.argv) > 1 else "pov_series/thumbnails/channel_profile.png"
s = skia.Surface(800, 800); d = D(s.getCanvas()); d.seed = 3; d.t = 1.0
d.r(-50, -50, 900, 900, "#2d6fb8", 0, 0)
for i in range(16):
    a = i * math.pi / 8; d.p([(400, 400)] + [(400 + math.cos(b) * 800, 400 + math.sin(b) * 800) for b in (a, a + .19)], "#ffffff", 0, a=.16)
with d.at(385, 1545, 3.0): PROPS["person"](d, 2.0, clock=1.0, mirrored=False, pose="stand", face="grin", **B.BARB)
with d.at(580, 618, 2.0, 8): PROPS["coin"](d, 2.0)
s.makeImageSnapshot().save(out, skia.kPNG)
