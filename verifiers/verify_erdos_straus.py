#!/usr/bin/env python3
"""Erdos-Straus verification stub — CLAIM-004 is UNVERIFIED until this runs against the sieve.
Reproducing the full 8e13 bound requires the corridor-sieve from GUINEA-PIG-TRENCH/erdos-straus-solver."""
import argparse, sys
ap = argparse.ArgumentParser()
ap.add_argument("--target", type=float, default=8e13)
a = ap.parse_args()
print("STATUS: UNVERIFIED — full-bound reproduction requires erdos-straus-solver corridor sieve.")
print("This verifier exits nonzero by policy: no claim enters VERIFIED without an executed run.")
sys.exit(1)
