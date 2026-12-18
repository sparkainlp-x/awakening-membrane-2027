# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# Preregistration v0.2.0 — corrected laws (frozen before measuring)

Classical toy / metaphor ONLY, same scope as v0.1.0. A5/A6 FAILs stay FAIL.
Corrected: persistence is resistance; depth is null; triad =
knowing broadcast + weak repair + shared reward.
Scored: 96 seeds/arm, primary 2029000+, robustness 2030000+, paired.

- B1 Just enough: f=0.05 cryst<=0.15 AND f=0.14 cryst>=0.55 AND f50 in [0.08,0.15].
- B2 Observer/scattered: f=0 observer cryst<=0.02, event=0, scattered-clustered f=0.11 >=0.15.
- B3 Resistance + enough under resistance: f=0.14 against=0.05 drop>=0.08
  AND triad (repair+shared) f=0.14 against=0.05 cryst>=0.70, event>=0.90
  AND triad against=0.11 at least 0.05 below triad against=0.05.
- B4 Triad superadditivity at f=0.11: (triad-base) - [(repair-base)+(shared-base)] >=0.03
  AND triad event>=0.90 AND knowing-off triad cryst<=0.25.
- B5 Persistence is resistance: det=0 minus det=0.3 at f=0.14 >=0.02
  AND det=0.3 f=0 cryst<=0.02 with order>=0.85 (ordered-wrong).
- B6 Depth null: |depth0.95-depth0.30|<=0.04 at f=0.11 AND at f=0.22.
- B7 Reward: shared-proxy>=0.25, shared-individual>=0.05, proxy order>=shared order (f=0.14).
- B8 Age/weakness: delay8 drop f=0.11 >=0.08, repair raises delay8 ceiling
  f=0.22 >=0.05, repair gain delay8 f=0.11 <=0.04.
- B9 Event: f=0.14 event>=0.90, f=0.05 event<=0.10, latency f=0.22 >=5 below f=0.14.
- B10 Allocation/removal: many-weak minus few-strong >=0.15 AND removal
  post_final<=0.30, BC<=0.555, recovered<=0.10.

Bars frozen before measuring v0.2.0.
