# One-off check (14 Dec): run the dialogue rewrite on a few real scripts and print what the free AIs return.
import sys, re, os
sys.path.insert(0, os.path.dirname(__file__))
from build import load_bank
from duo3d import SCENES, _facts
src = open(os.path.join(os.path.dirname(__file__), "duo3d.py"), encoding="utf-8").read()
blk = src[src.index('    hk = ""; body = list(s["lines"])'):src.index('    if len(body) <= 4:   # fall back')]
blk = "\n".join(l[4:] for l in blk.splitlines())
items = [p for p in load_bank() if len(p.get("lines", [])) <= 4][:4]
for s in items:
    nm = s.get("names") or SCENES[s.get("scene", "teashop")]["names"]
    print("=====", s["id"], nm, flush=True)
    g = {"s": s, "nm": nm, "re": re, "_facts": _facts}
    exec(blk, g)
    for l in g["body"]: print("  ", l, flush=True)
