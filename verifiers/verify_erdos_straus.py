#!/usr/bin/env python3
"""Verify Erdos-Straus v113 sieve claims from KAGGLE_OUTPUT_RECORD.jsonl.
CLAIM-004: deterministic solution counts per config at 1e9 + mod9 corridor fully solved.
Full-bound (8e13) reproduction requires GPU runs — see CLAIM-005."""
import json, os, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve()
CANDIDATES = [
    os.environ.get("ERDOS_RECORD"),
    HERE.parent.parent.parent / "Projects" / "erdos-straus-solver" / "KAGGLE_OUTPUT_RECORD.jsonl",
    HERE.parent.parent.parent / "Projects" / "erdos-straus" / "KAGGLE_OUTPUT_RECORD.jsonl",
    r"C:\Users\dasha\Projects\erdos-straus\KAGGLE_OUTPUT_RECORD.jsonl",  # legacy absolute
]

RECORD = None
runs = []
for cand in CANDIDATES:
    if not cand:
        continue
    try:
        with open(cand, encoding="utf-8") as f:
            recs = [json.loads(l) for l in f if l.strip()]
        if recs:
            RECORD, runs = str(cand), recs
            break
    except (OSError, json.JSONDecodeError) as e:
        print(f"  [skip] {cand}: {e}")
        continue

if not runs:
    print("FAIL: no parseable sieve record in candidates:")
    [print(f"  - {c}") for c in CANDIDATES if c]
    sys.exit(1)

print(f"record: {RECORD} ({len(runs)} runs)")
at1e9 = [r for r in runs if r.get("target") == 1000000000]

# 1. mod9 corridor consistency across runs that report it
mod9_runs = [r for r in at1e9 if "mod9_unique_n" in r]
mod9_ok = bool(mod9_runs) and all(r.get("mod9_unique_n") == 300000 for r in mod9_runs)
# 2. dominant configs are deterministic (identical hash across repeats;
#    records use "hash", older ones "self_hash" -- normalize, report drift)
def _h(r):
    return r.get("hash") or r.get("self_hash")
hashed = [r for r in at1e9 if _h(r)]
unhashable = len(at1e9) - len(hashed)
c = Counter(_h(r)[:12] for r in hashed)
det = {h: n for h, n in c.items() if n >= 5}
# 3. each dominant hash maps to exactly one solution count
consistent = all(len({r.get("solutions") for r in hashed if _h(r).startswith(h)}) == 1 for h in det)

print(f"runs at 1e9: {len(at1e9)} (with mod9 field: {len(mod9_runs)}, hashed: {len(hashed)}, unhashable: {unhashable})")
print(f"mod9 corridor 300k/300k consistent: {mod9_ok}")
print(f"deterministic configs: {[(h,n) for h,n in det.items()]}")
print(f"hash-to-solutions consistent: {consistent}")
ok = mod9_ok and consistent and len(det) >= 2
print("VERDICT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
