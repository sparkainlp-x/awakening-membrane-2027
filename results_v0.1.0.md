# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# Results v0.1.0 — 8/10 primary + 8/10 robustness (48/arm)

Classical toy / metaphor only. No Earth/2027/trauma/consciousness claim.

- Sweep cryst f=0/.05/.08/.11/.14/.18/.22:
  0.000/0.060/0.176/0.450/0.663/0.738/0.785, f50=0.117 both sets.
  Just enough is real in-toy: steep carrier threshold near 1 in 8.
- Observer 0.000, event 0. Scattered beats clustered (A2 PASS).
- Resistance: agents-against 0.05 and common-mode c=0.10 both cut
  crystallization hard (A3 PASS). Knowing-off collapses (A4 PASS).
- **A5 FAIL both:** self-determination as persistence det=0.3 gives
  0.626/0.622 vs 0.663/0.661 — persistence stabilises the low state,
  it is resistance, not awakening fuel.
- **A6 FAIL both:** depth 0.95 minus 0.30 = -0.011/-0.014 — going
  lower buys no potential; dynamics erase initial depth.
- Reward: shared 0.796 > individual 0.666 > proxy 0.286, proxy order
  highest (ordered-wrong) (A7 PASS).
- Age sets threshold, weakness sets ceiling (A8 PASS); crystallize
  event f=0.14 rate>=0.90, latency falls with f (A9 PASS).
- Allocation many-weak beats few-strong dose-matched; carrier removal
  post_final 0.160/0.159, SD ~0.03, unimodal tight band, recovered 0
  (A10 PASS). Ratchet needs carriers.

FAILs A5/A6 kept forever. Corrected laws in prereg_v0.2.0.md, fresh seeds.
