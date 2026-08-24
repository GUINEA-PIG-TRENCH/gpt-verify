#!/usr/bin/env python3
"""Verify mod9 x3 breach stratification. Ported from Kaggle kernel v5 (2026-08-24).
Expected: div-3 stratum breach rate 1.0, coprime-3 rate exactly 1/3, gap 2/3."""
import sys
rows=[]; coprime=[]; div3=[]
for p in range(1,10):
    for m in range(1,10):
        theta=(p*m)%9
        hit = theta in (0,3,6)
        rows.append(hit)
        (div3 if p%3==0 else coprime).append(hit)
gap = sum(div3)/len(div3) - sum(coprime)/len(coprime)
print(f"div3 rate:     {sum(div3)/len(div3):.4f}")
print(f"coprime3 rate: {sum(coprime)/len(coprime):.4f}")
print(f"stratification gap: {gap:.4f}")
ok = abs(gap - 2/3) < 1e-9 and sum(div3)==27 and sum(coprime)==18
print("VERDICT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
