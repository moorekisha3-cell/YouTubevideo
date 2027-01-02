#!/usr/bin/env python3
"""Usage: python3 pov_series/build.py [broke_landlord casino_owner billionaires_assistant paying_off_mortgage buy_or_rent_after_60 lottery_silence three_traders tbill_ladder] [--out DIR] [--sheet]"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import core
ap = argparse.ArgumentParser(); ap.add_argument("videos", nargs="*"); ap.add_argument("--out", default="pov_series/out"); ap.add_argument("--sheet", action="store_true"); ap.add_argument("--jobs", type=int, default=os.cpu_count())
a = ap.parse_args()
if __name__ == "__main__":
    os.makedirs(a.out, exist_ok=True)
    for n in a.videos or ["broke_landlord", "casino_owner", "billionaires_assistant", "paying_off_mortgage", "buy_or_rent_after_60", "lottery_silence", "three_traders", "tbill_ladder"]:
        m = "videos." + n
        if a.sheet: core.sheet(m, f"{a.out}/{n}_sheet.png")
        else:
            print(*core.build(m, a.out, a.jobs)); v = sys.modules[m]
            open(f"{a.out}/{n}_chapters.txt", "w").write("\n".join(core.chapters(v)) + "\n")
