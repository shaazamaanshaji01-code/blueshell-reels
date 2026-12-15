# Preview (owner asked 15 Dec): build 1 reel with the current engine into preview/, nothing is posted or saved to the library.
import sys, os, random, json
sys.path.insert(0, os.path.dirname(__file__))
from build import load_bank, with_kw, place
import duo3d
os.makedirs("preview", exist_ok=True)
bank = [s for s in load_bank() if s.get("kind") == "duo3d"]
random.seed(int(os.environ.get("SEED", "7")))
for s in random.sample(bank, 3):
    man = {"items": []}
    try:
        x = with_kw(place(s, man), man)
        duo3d.build(x, f"preview/{s['id']}.mp4", seed=1); print("built", s["id"]); break
    except Exception as e: print("skip", s["id"], e)
