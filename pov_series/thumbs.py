#!/usr/bin/env python3
"""Render the 1280x720 thumbnails: python3 pov_series/thumbs.py [outdir]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
from engine.draw import D, W, H
from engine.props import PROPS
from engine.bgs import BGS
from videos import broke_landlord as L, casino_owner as C, billionaires_assistant as A
out = sys.argv[1] if len(sys.argv) > 1 else "pov_series/thumbnails"; os.makedirs(out, exist_ok=True)

def thumb(name, bg, items):
    s = skia.Surface(1280, 720); c = s.getCanvas(); c.scale(1280 / W, 1280 / W); d = D(c); d.seed = 3; d.t = 1.0
    BGS[bg[0]](d, 1.0, **bg[1])
    for k, x, y, sc, kw in items:
        rot = kw.pop("rot", 0); flip = kw.pop("flip", False)
        with d.at(x, y, sc, rot, sx=-sc if flip else None): PROPS[k](d, 2.0, clock=1.0, mirrored=flip, **kw) if k == "person" else PROPS[k](d, 2.0, **kw)
    s.makeImageSnapshot().save(f"{out}/{name}.png", skia.kPNG)

thumb("broke_landlord", ("flat", dict(c="#3d6fc4", rays=True)), [
    ("house", 1390, 1000, 1.45, dict(sad=True)), ("water", 960, 1090, 1, dict(w=2400, h=150)), ("raccoon", 1690, 1010, 1.2, dict(crown=True)),
    ("person", 620, 1180, 2.0, dict(pose="panic", face="panic", **L.YOU)),
    ("big", 480, 130, 1, dict(text="BROKE", size=200, fill="#ffd23f", rot=-4)), ("money", 1000, 640, 2.2, dict(text="$86", up=False, rot=7))])
thumb("casino_owner", ("casino", {}), [
    ("roulette", 1430, 470, 1.55, {}), ("chipwall", 1400, 1060, 1.5, dict(cols=6, n=10)),
    ("person", 560, 1200, 2.1, dict(pose="cross", face="sly", **C.YOU)),
    ("big", 1330, 250, 1, dict(text="THE HOUSE", size=170, fill="#ffd23f", rot=-3)), ("big", 1330, 440, 1, dict(text="ALWAYS WINS?", size=150, rot=-3))])
thumb("billionaires_assistant", ("cabin", {}), [
    ("jetseat", 1430, 1080, 2.0, {}), ("lobster", 1470, 690, 1.75, {}),
    ("person", 560, 1190, 2.0, dict(pose="shrug", face="tired", **A.YOU)),
    ("big", 1400, 140, 1, dict(text="HIS SEAT", size=190, fill="#ffd23f", rot=-3)), ("big", 420, 170, 1, dict(text="MY SEAT?", size=150, rot=-5))])
from videos import paying_off_mortgage as M
thumb("paying_off_mortgage", ("flat", dict(c="#2e9e5b", rays=True)), [
    ("house", 1420, 1060, 1.35, {}), ("person", 560, 1200, 2.05, dict(pose="panic", face="shock", **M.YOU)),
    ("big", 560, 150, 1, dict(text="PAID OFF!", size=190, fill="#ffd23f", rot=-4)), ("stamp", 1420, 640, 2.1, dict(text="NOT YET"))])
from videos import buy_or_rent_after_60 as R
thumb("buy_or_rent_after_60", ("flat", dict(c="#ffb02f", rays=True)), [
    ("house", 960, 1010, .95, {}), ("person", 340, 1200, 1.95, dict(pose="hips", face="sly", **R.BARB)), ("person", 1580, 1200, 1.95, dict(pose="shrug", face="shock", **R.RITA)),
    ("big", 420, 150, 1, dict(text="BUY?", size=250, fill="#5aa0ff", rot=-4)), ("big", 1500, 150, 1, dict(text="RENT?", size=250, fill="#ff8fae", rot=4)),
    ("big", 960, 960, 1, dict(text="AFTER 60", size=170))])
from videos import lottery_silence as Q
thumb("lottery_silence", ("flat", dict(c="#7b3fa0", rays=True)), [
    ("person", 520, 1210, 2.1, dict(pose="hold", face="shock", **Q.YOU)), ("ticket", 1380, 690, 1.75, dict(rot=6)),
    ("big", 1290, 200, 1, dict(text="TELL NO ONE", size=185, fill="#ffd23f", rot=-3)), ("big", 1400, 985, 1, dict(text="$100,000,000", size=130, fill="#5fd06f"))])
BOSS = {**C.YOU, "shades": True}
thumb("casino_owner_v2", ("flat", dict(c="#4a2a8f", rays=True)), [
    ("rain", 960, 540, 1, dict(n=12, s=1.2, seed=8)),
    ("person", 620, 1290, 2.75, dict(pose="hips", face="grin", **BOSS)),
    ("cash", 130, 1090, 1.9, dict(n=5)), ("cash", 1110, 1090, 1.9, dict(n=4)), ("cash", 620, 1120, 1.9, dict(n=2)), ("chips", 330, 1085, 2.0, dict(n=6)), ("chips", 910, 1085, 2.0, dict(n=5, c="#2d55b8")), ("chips", 1130, 850, 2.0, dict(n=3, c="#23232c")),
    ("person", 1500, 1070, 1.3, dict(pose="panic", face="cry", **C.TOM)),
    ("big", 1440, 150, 1, dict(text="YOU LOSE.", size=180, rot=-3)), ("big", 1440, 355, 1, dict(text="I GET PAID.", size=170, fill="#ffd23f", rot=-3))])
from videos import three_traders as T3
thumb("three_traders", ("flat", dict(c="#2a3466", rays=True)), [
    ("person", 330, 1230, 1.9, dict(pose="panic", face="shock", **T3.ZIP)), ("person", 960, 1230, 1.9, dict(pose="cross", face="sly", **T3.DANA)), ("person", 1590, 1230, 1.9, dict(pose="hips", face="sleep", **T3.WALT)),
    ("big", 330, 130, 1, dict(text="SCALPER", size=150, fill="#ff7a70", rot=-3)), ("big", 960, 130, 1, dict(text="DAY", size=190, fill="#7db4ff")), ("big", 1590, 130, 1, dict(text="SWING", size=170, fill="#7fe08f", rot=3)),
    ("label", 330, 985, 1.5, dict(text="40 seconds", size=66)), ("label", 960, 985, 1.5, dict(text="6 hours", size=66)), ("label", 1520, 985, 1.5, dict(text="9 days", size=66))])
from videos import tbill_ladder as TB
thumb("tbill_ladder", ("flat", dict(c="#2e9e5b", rays=True)), [
    ("person", 400, 1290, 2.5, dict(pose="hold", face="grin", **TB.BARB)), ("coffee", 830, 930, 1.2, {}),
    ("big", 1290, 170, 1, dict(text="T-BILLS", size=260, fill="#ffd23f", rot=-3)), ("big", 1330, 420, 1, dict(text="PAID EVERY MONTH", size=130, rot=-3)),
    ("tbill", 1430, 790, 1.25, dict(face="+$110", term="a month, on $30,000"))])
