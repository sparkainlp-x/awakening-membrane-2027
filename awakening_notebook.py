# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Notebook companion (same cells as awakening_notebook.ipynb). Toy only:
no Earth/2027/trauma/consciousness claim."""
from awakening import arm, f50, distribution_stats

S = list(range(20270000, 20270048))  # illustrative, unscored

# 1. Just enough carriers?
fs = [0, .05, .08, .11, .14, .18, .22]
vals = [arm(S, f_for=f)["crystallized"] for f in fs]
print("sweep", dict(zip(fs, [round(v, 3) for v in vals])),
      "f50", round(f50(fs, vals), 3))

# 2. Resistance vs triad (knowing + weak repair + shared reward)
for name, kw in [("f.14", dict(f_for=.14)),
                 ("f.14 against.05", dict(f_for=.14, f_against=.05)),
                 ("triad against.05", dict(f_for=.14, f_against=.05,
                                           repair="weak", reward="shared")),
                 ("triad knowing-off", dict(f_for=.11, repair="weak",
                                            reward="shared", knowing=False))]:
    a = arm(S, **kw)
    print(name, "cryst", round(a["crystallized"], 3),
          "event", round(a["event"], 3))

# 3. Reward: proxy trap vs shared
for mode in ["proxy", "individual", "shared"]:
    a = arm(S, f_for=.14, reward=mode)
    print(mode, "cryst", round(a["crystallized"], 3),
          "order", round(a["order"], 3))

# 4. Persistence/depth nulls (A5/A6 FAILs)
print("det.3", round(arm(S, f_for=.14, det=.3)["crystallized"], 3),
      "vs det0", round(arm(S, f_for=.14)["crystallized"], 3))
print("depth.95", round(arm(S, f_for=.11, depth=.95)["crystallized"], 3),
      "vs depth.30", round(arm(S, f_for=.11, depth=.30)["crystallized"], 3))

# 5. Carrier removal: tight band, ratchet needs carriers
a = arm(S, f_for=.22, remove_after=True)
print("removal post", round(a["post_final"], 3),
      distribution_stats(a["post_per_seed"]))
