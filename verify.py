#!/usr/bin/env python3
"""gpt-verify CLI: validate claims.jsonl and execute reproduction commands."""
import argparse, json, subprocess, sys
from pathlib import Path

REQUIRED = {"id","claim","category","kernel_ref","evidence_url","status","date","reproducible_command","scope","limitation"}

def load_claims(path):
    claims = []
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"): continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as e:
                sys.exit(f"[ERROR] line {i}: invalid JSON: {e}")
            missing = REQUIRED - set(rec)
            if missing:
                sys.exit(f"[ERROR] line {i} ({rec.get('id','?')}) missing: {missing}")
            claims.append(rec)
    return claims

def main():
    ap = argparse.ArgumentParser(description="gpt-verify runner")
    ap.add_argument("--claim-id"); ap.add_argument("--all", action="store_true")
    ap.add_argument("--validate-only", action="store_true")
    a = ap.parse_args()
    p = Path(__file__).parent / "claims.jsonl"
    claims = load_claims(p)
    print(f"Loaded {len(claims)} claim records.")
    if a.validate_only:
        print("Schema validation OK.")
        return
    sel = claims
    if a.claim_id:
        sel = [c for c in claims if c["id"].upper() == a.claim_id.upper()]
        if not sel: sys.exit(f"Claim '{a.claim_id}' not found.")
    fails = 0
    for c in sel:
        print(f"\n> [{c['id']}] {c['claim'][:80]}...")
        r = subprocess.run(c["reproducible_command"], shell=True)
        ok = r.returncode == 0
        print(f"  {'PASS' if ok else 'FAIL'} [{c['id']}]")
        fails += 0 if ok else 1
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
