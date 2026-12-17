#!/usr/bin/env python3
"""Verify theme-1 claim: 17 standalone browser builds present at workspace root.

Each file must exist, be >= 8KB, contain an <html> marker and a render-loop
marker (requestAnimationFrame / THREE / WebGL). Structural presence only --
does not assert gameplay or render correctness. Fails loudly (nonzero exit).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent  # workspace root

EXPECTED = [
    "ascii_garage_shape_fill.html",
    "ASCII_OPENWORLD_DIRECTORS_CUT.html",
    "ASCII_TURBO_CHAMPIONSHIP_V5.html",
    "ASCII_TURBO_OPENWORLD.html",
    "ASCII_TURBO_OPENWORLD_EMBELLISHED.html",
    "ASCII_TURBO_RACER_2.html",
    "ASCII_TURBO_RACER_OPTIMIZED.html",
    "hybrid_fortress_ascii.html",
    "hybrid_planet_ascii.html",
    "hyperrealistic_ascii_openworld.html",
    "hyperrealistic_ascii_openworld_v1_1.html",
    "HYPER_TURBO_BEST.html",
    "HYPER_TURBO_CHAMPIONSHIP.html",
    "kinetic_field_ascii_world.html",
    "kinetic_field_ascii_world_rapier.html",
    "negative-bloom-vortex.html",
    "TRENCH_HORIZON_OPENWORLD.html",
]

RENDER = re.compile(r"requestAnimationFrame|THREE\.|[Ww]ebGL")


def main():
    fails = 0
    for name in EXPECTED:
        p = ROOT / name
        if not p.is_file():
            print(f"  MISSING {name}")
            fails += 1
            continue
        size = p.stat().st_size
        text = p.read_text(encoding="utf-8", errors="replace")
        ok_html = "<html" in text.lower()
        ok_render = bool(RENDER.search(text))
        ok_size = size >= 8000
        if ok_html and ok_render and ok_size:
            print(f"  ok {name} ({size}B)")
        else:
            print(f"  BAD {name} size={size} html={ok_html} render={ok_render}")
            fails += 1
    print(f"checked {len(EXPECTED)}, failures {fails}")
    print("VERDICT:", "PASS" if fails == 0 else "FAIL")
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
