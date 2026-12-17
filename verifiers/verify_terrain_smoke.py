#!/usr/bin/env python3
"""Verify theme-2 claim: hyperpoly-terrain gradient smoke test passes.

Runs the same JS-proxy check as hyperpoly CI
(`testGradientBrick(16)` in game/compute/geology_quantizer.js) via node,
using paths relative to this file (portable -- no hardcoded drive paths).
JS-proxy algorithmic check only; does not execute WGSL on GPU and does not
reproduce mass-drift / benchmark claims. Fails loudly (nonzero exit).
"""
import subprocess
import sys
from pathlib import Path

HYPERPOLY = Path(__file__).resolve().parent.parent.parent / "hyperpoly-terrain"
TARGET = HYPERPOLY / "game" / "compute" / "geology_quantizer.js"

JS = (
    "import('./game/compute/geology_quantizer.js').then(m => {"
    " const ok = m.testGradientBrick(16);"
    " console.log('SMOKE:', ok); process.exit(ok ? 0 : 1); })."
    "catch(e => { console.error('FAIL:', e.message); process.exit(1); })"
)


def main():
    if not TARGET.is_file():
        print(f"FAIL: quantizer missing at {TARGET}")
        sys.exit(1)
    try:
        r = subprocess.run(["node", "-e", JS], cwd=HYPERPOLY,
                           capture_output=True, text=True, timeout=120)
    except FileNotFoundError:
        print("FAIL: node not on PATH")
        sys.exit(1)
    except subprocess.TimeoutExpired:
        print("FAIL: node smoke timed out")
        sys.exit(1)
    print((r.stdout or "").strip())
    if r.stderr.strip():
        print(r.stderr.strip()[-500:])
    ok = r.returncode == 0 and "SMOKE: true" in (r.stdout or "")
    print("VERDICT:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
