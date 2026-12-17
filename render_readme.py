#!/usr/bin/env python3
"""Renders README.md claims table from claims.jsonl."""
import json
from pathlib import Path

HEADER = """# gpt-verify — Empirical Claim & Verification Registry

> **Verified, not vibes.** Machine-checked verification records for research claims, compute benchmarks, and structural representations. Every claim maps to a reproducible command and a live artifact.

| Claim ID | Category | Claim | Evidence | Local Reproduction | Status |
|---|---|---|---|---|---|
"""

FOOTER = """
## Reproduction

```bash
python verify.py --validate-only          # schema check
python verifiers/verify_fractype.py       # CLAIM-001/002
python verifiers/verify_mod9_stratification.py  # CLAIM-003
python verifiers/verify_ascii_builds.py       # CLAIM-008
python verifiers/verify_terrain_smoke.py      # CLAIM-009
```

## Registry Policy

1. **No claim enters VERIFIED without an executed run** — either a Kaggle kernel stdout capture or a local verifier pass.
2. **UNVERIFIED claims stay visible.** They render in the table with their intended reproduction path.
3. **Evidence URLs are checked before entry.** A dead link is worse than no registry.
4. **Verifiers must fail loudly.** Exit nonzero on any mismatch.

## Cross-repo badge

```markdown
[![Verified by gpt-verify](https://img.shields.io/badge/evidence-gpt--verify-success)](https://github.com/GUINEA-PIG-TRENCH/gpt-verify)
```
"""

def main():
    root = Path(__file__).parent
    rows = []
    for line in (root/"claims.jsonl").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        r = json.loads(line)
        status = f"**VERIFIED**" if r["status"]=="VERIFIED" else "UNVERIFIED"
        rows.append(f"| `{r['id']}` | {r['category']} | {r['claim']} | [{r['kernel_ref']}]({r['evidence_url']}) | `{r['reproducible_command']}` | {status} |")
    (root/"README.md").write_text(HEADER + "\n".join(rows) + "\n" + FOOTER, encoding="utf-8")
    print("README.md generated:", len(rows), "claims")

if __name__ == "__main__":
    main()
