# gpt-verify — Empirical Claim & Verification Registry

> **Verified, not vibes.** Machine-checked verification records for research claims, compute benchmarks, and structural representations. Every claim maps to a reproducible command and a live artifact.

| Claim ID | Category | Claim | Evidence | Local Reproduction | Status |
|---|---|---|---|---|---|
| `CLAIM-001` | representation | FracType canonical schema renders all 8 VinculumRole variants (GROUPING, DIVISION, MULTIPLICATION, REPETITION, RADICAL, CONJUGATE, COMPLEMENT, NEGATION) with correct distinguishing bar glyphs — 8/8 pass | [commencethescourge/fractype-v3-microfrac-training](https://www.kaggle.com/code/commencethescourge/fractype-v3-microfrac-training) | `python verifiers/verify_fractype.py` | **VERIFIED** |
| `CLAIM-002` | representation | Prototype typing machine resolves contractions (NEGATION), 5+ digit numbers (GROUPING), and snippets (REPETITION) with all bracket ghosts swallowed (0 pending) at 1.0217 raw-to-emitted char ratio | [commencethescourge/fractype-v3-microfrac-training](https://www.kaggle.com/code/commencethescourge/fractype-v3-microfrac-training) | `python verifiers/verify_fractype.py --typing-only` | **VERIFIED** |
| `CLAIM-003` | number-theory | mod9 x3 breach detector stratifies exactly: p divisible by 3 breaches at rate 1.0000 (27/27), p coprime to 3 breaches at uniform rate 0.3333 (18/54); stratification gap 0.6667 | [commencethescourge/fractype-v3-microfrac-training](https://www.kaggle.com/code/commencethescourge/fractype-v3-microfrac-training) | `python verifiers/verify_mod9_stratification.py` | **VERIFIED** |
| `CLAIM-004` | number-theory | Erdos-Straus v113 sieve at target 1e9: deterministic solution counts per config (2,529,425 canonical config, reproduced across 9+ runs with identical hash fd9a1b60...; 2,526,522 local variant, 17 runs, hash 24f0f741...); mod24=9 corridor fully solved (300000/300000 unique n) across all 29 recorded runs | [commencethescourge/erdos-t4-sieve](https://www.kaggle.com/code/commencethescourge/erdos-t4-sieve) | `python verifiers/verify_erdos_straus.py --target 1e9` | UNVERIFIED |
| `CLAIM-005` | number-theory | Erdos-Straus conjecture holds without counterexample to ~8x10^13 (hot-corridor sieve, Kaggle GPU runs) | [commencethescourge/erdos-t4-sieve](https://www.kaggle.com/code/commencethescourge/erdos-t4-sieve) | `python verifiers/verify_erdos_straus.py --target 8e13` | UNVERIFIED |
| `CLAIM-006` | formal-proof | Scaling lemma machine-checked in Lean 4 (Mathlib v4.28.0): m | n with 0 < n and HasDecomposition m implies HasDecomposition n — witness scales all three denominators by n/m. Also sorry-free: identity4, identity3, corridor_mod24, corridor_div3, scaling. PR #2 merged at 5047aa3 after green lean CI | [COMMENCINGTHESCOURGE/erdos-straus-solver@5047aa3](https://github.com/COMMENCINGTHESCOURGE/erdos-straus-solver/pull/2) | `python verifiers/verify_formal_proof.py` | **VERIFIED** |
| `CLAIM-007` | open-frontier | one_mod_840 remains the leading open obligation: 5 sorries total across Targets.lean + Scaling.lean (one_mod_840, tier1_prime_square, tier2_prime_square, family_one, erdosStrausConjecture pair). Computational attack: Family-1 closed form covers ~59% of k<=200; generalized a-family sweep zero-uncovered over k<=300; scaling lemma (CLAIM-006) provides the divisor-closure reduction | [COMMENCINGTHESCOURGE/erdos-straus-solver@master](https://github.com/COMMENCINGTHESCOURGE/erdos-straus-solver/blob/master/research/one_mod_840_attack_notes.md) | `python verifiers/verify_formal_proof.py --show-sorries` | UNVERIFIED |
| `CLAIM-008` | interactive-media | 17 standalone browser builds (ASCII/TURBO/TRENCH/kinetic/hyperreal + negative-bloom-vortex) present at workspace root, each >=8KB with render-loop marker | [GUINEA-PIG-TRENCH/guinea-pig-trench-portal](https://github.com/GUINEA-PIG-TRENCH/guinea-pig-trench-portal) | `python verifiers/verify_ascii_builds.py` | UNVERIFIED |
| `CLAIM-009` | simulation | hyperpoly-terrain geology_quantizer gradient smoke testGradientBrick(16) passes (max error ~2.4e-4) | [GUINEA-PIG-TRENCH/hyperpoly-terrain](https://github.com/GUINEA-PIG-TRENCH/hyperpoly-terrain) | `python verifiers/verify_terrain_smoke.py` | **VERIFIED** |
| `CLAIM-010` | software-testing | shadergate-mvp milestone 4: 13/13 tests pass, including negative controls for missing/tampered Stripe metadata, tampered webhooks, and deprecated OpenCode bindings. | [GUINEA-PIG-TRENCH/shadergate-mvp@5b25cf17be724deb9c695e80af09565be692cfea](https://github.com/GUINEA-PIG-TRENCH/shadergate-mvp) | `python verifiers/verify_published_repo.py shadergate-mvp` | **VERIFIED** |
| `CLAIM-011` | scientific-software | simp-voxel-core 0.1.1: 22/22 pytest pass after a clean editable install with numpy/scipy; exact Hex8 physics, fuzz parity, adjoint gradients, negative controls, exports, and proof chain. | [GUINEA-PIG-TRENCH/simp-voxel-core@45a8c62d384ef701303d19fe3f69aaf13cb17b39](https://github.com/GUINEA-PIG-TRENCH/simp-voxel-core) | `python verifiers/verify_published_repo.py simp-voxel-core` | **VERIFIED** |
| `CLAIM-012` | media-pipeline | cinema-fabric EP001: 29/29 FLUXFLIP conformance tests pass and the clean-room Node verifier passes with two 1-bit tamper negatives rejected; master is 180.0s, 1920x1080 H.264/AAC. | [GUINEA-PIG-TRENCH/cinema-fabric@ec014262396722369a21ea85431d05ee63480554](https://github.com/GUINEA-PIG-TRENCH/cinema-fabric) | `python verifiers/verify_published_repo.py cinema-fabric` | **VERIFIED** |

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
