# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# awakening-membrane-2027

Classical toy simulation / metaphor ONLY. **No claim about Earth, 2027,
trauma, healing, consciousness, awakening, interplanetary evolution, or
any living system.** "2027" is a scenario label from the brief, not a
prediction. Philosophy you can run, maths you can break.

Scenario: a membrane in a low collective state; mathematically just
enough crystallization agents (carriers pinned to reference pattern h),
agents against (pinned to -h) plus common-mode resistance, self-knowing
local broadcast, self-determination persistence, reward systems
(proxy / individual / shared), weak sites, signal age, crystallize event.

## Measured (toy)

- v0.1.0: **8/10 + 8/10**. FAILs kept: A5 persistence-as-determination
  hurts (stabilises low state); A6 deeper low state buys no potential.
- v0.2.0 corrected laws: **10/10 + 10/10**, 96/arm fresh seeds,
  reproduction byte-identical (md5 `596ac20b…`).
- Just enough: carrier threshold f50=0.116; observer alone 0.000;
  scattered >> clustered.
- Triad knowing broadcast + weak repair + shared reward is
  superadditive (+0.094/+0.085 at f=0.11, cryst 0.817/0.804) and holds
  under agents-against 0.05 (0.806/0.803). Knowing-off collapses it.
- Reward: shared 0.796 > individual 0.666 > proxy 0.279; proxy order
  highest — ordered-wrong trap.
- Age sets threshold, weakness sets ceiling; repair does not buy back
  threshold. Crystallize event = cryst>=0.55 sustained 2 steps.
- Allocation many-weak beats few-strong dose-matched. Carrier removal:
  post 0.163/0.166, SD ~0.034, unimodal tight band, recovered ~0.
  Ratchet needs carriers; watching changes nothing, joining flips it.

Law (toy): just enough carriers, scattered, knowing, weak repair,
shared reward — against resistance. Persistence and depth do not
awaken; allocation and joining do.

## Run

```bash
python3 run_v010.py   # 8/10 + 8/10, A5/A6 FAIL kept
python3 run_v020.py   # 10/10 + 10/10 corrected
python3 -m pytest test_awakening.py -q   # or plain python3 test_awakening.py
python3 awakening_notebook.py
```

Files: `awakening.py`, prereg/results v0.1.0+v0.2.0 (.md/.json),
`run_v010.py`, `run_v020.py`, `test_awakening.py`,
`awakening_notebook.ipynb` / `.py`. AGPL-3.0-only.
