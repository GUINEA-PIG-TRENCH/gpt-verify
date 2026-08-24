#!/usr/bin/env python3
"""Verify Erdos-Straus v113 sieve claims from KAGGLE_OUTPUT_RECORD.jsonl.
CLAIM-004: deterministic solution counts per config at 1e9 + mod9 corridor fully solved.
Full-bound (8e13) reproduction requires GPU runs — see CLAIM-005."""
import json, os, sys
from collections import Counter

RECORD = os.environ.get("ERDOS_RECORD",
    r"C:\Users\dasha\Projects\erdos-straus\KAGGLE_OUTPUT_RECORD.jsonl")

if not os.path.exists(RECORD):
    print(f"FAIL: no sieve record at {RECORD}"); sys.exit(1)

runs = [json.loads(l) for l in open(RECORD, encoding="utf-8") if l.strip()]
at1e9 = [r for r in runs if r.get("target") == 1000000000]

# 1. mod9 corridor consistency across ALL runs
mod9_ok = all(r.get("mod9_unique_n")==300000 for r in at1e9 if "mod9_unique_n" in r)
# 2. dominant configs are deterministic (identical hash across repeats)
c = Counter(r["hash"][:12] for r in at1e9)
det = {h:n for h,n in c.items() if n >= 5}
# 3. each dominant hash maps to exactly one solution count
consistent = all(len({r["solutions"] for r in at1e9 if r["hash"].startswith(h)})==1 for h in det)

print(f"runs at 1e9: {len(at1e9)}")
print(f"mod9 corridor 300k/300k consistent: {mod9_ok}")
print(f"deterministic configs: {[(h,n) for h,n in det.items()]}")
print(f"hash-to-solutions consistent: {consistent}")
ok = mod9_ok and consistent and len(det) >= 2
print("VERDICT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
