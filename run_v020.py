# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v0.2.0 corrected laws. Prereg frozen in prereg_v0.2.0.md. Toy only."""
import json
from awakening import arm, f50, distribution_stats

FS = [0, .05, .08, .11, .14, .18, .22]


def evaluate(base, n=96):
    S = list(range(base, base + n))
    sweep = {f: arm(S, f_for=f) for f in FS}
    triad11 = arm(S, f_for=.11, repair="weak", reward="shared")
    a = {
        "sweep": {str(f): sweep[f]["crystallized"] for f in FS},
        "f50": f50(FS, [sweep[f]["crystallized"] for f in FS]),
        "observer": arm(S, f_for=0, observer=True),
        "clustered11": arm(S, f_for=.11, layout="clustered_balanced"),
        "against05": arm(S, f_for=.14, f_against=.05),
        "triad_against05": arm(S, f_for=.14, f_against=.05,
                               repair="weak", reward="shared"),
        "triad_against11": arm(S, f_for=.14, f_against=.11,
                               repair="weak", reward="shared"),
        "triad11": triad11,
        "repair11": arm(S, f_for=.11, repair="weak"),
        "shared11": arm(S, f_for=.11, reward="shared"),
        "triad11_knowoff": arm(S, f_for=.11, repair="weak",
                               reward="shared", knowing=False),
        "det03": arm(S, f_for=.14, det=.3),
        "det03_f0": arm(S, f_for=0, det=.3),
        "depth95_11": arm(S, f_for=.11, depth=.95),
        "depth30_11": arm(S, f_for=.11, depth=.30),
        "depth95_22": arm(S, f_for=.22, depth=.95),
        "depth30_22": arm(S, f_for=.22, depth=.30),
        "proxy": arm(S, f_for=.14, reward="proxy"),
        "shared": arm(S, f_for=.14, reward="shared"),
        "individual": arm(S, f_for=.14, reward="individual"),
        "delay8_11": arm(S, f_for=.11, delay=8),
        "delay8_22": arm(S, f_for=.22, delay=8),
        "delay8_22_repair": arm(S, f_for=.22, delay=8, repair="weak"),
        "delay8_11_repair": arm(S, f_for=.11, delay=8, repair="weak"),
        "many_weak": arm(S, f_for=.22, k_pin=1.5),
        "removal": arm(S, f_for=.22, remove_after=True),
    }
    a["removal_dist"] = distribution_stats(a["removal"]["post_per_seed"])
    c14, c11 = sweep[.14]["crystallized"], sweep[.11]["crystallized"]
    superadd = ((triad11["crystallized"] - c11)
                - (a["repair11"]["crystallized"] - c11)
                - (a["shared11"]["crystallized"] - c11))
    a["triad_superadditivity"] = superadd
    claims = {
        "B1": sweep[.05]["crystallized"] <= .15 and c14 >= .55
              and .08 <= a["f50"] <= .15,
        "B2": a["observer"]["crystallized"] <= .02
              and a["observer"]["event"] == 0
              and c11 - a["clustered11"]["crystallized"] >= .15,
        "B3": c14 - a["against05"]["crystallized"] >= .08
              and a["triad_against05"]["crystallized"] >= .70
              and a["triad_against05"]["event"] >= .90
              and a["triad_against05"]["crystallized"]
              - a["triad_against11"]["crystallized"] >= .05,
        "B4": superadd >= .03 and triad11["event"] >= .90
              and a["triad11_knowoff"]["crystallized"] <= .25,
        "B5": c14 - a["det03"]["crystallized"] >= .02
              and a["det03_f0"]["crystallized"] <= .02
              and a["det03_f0"]["order"] >= .85,
        "B6": abs(a["depth95_11"]["crystallized"]
                  - a["depth30_11"]["crystallized"]) <= .04
              and abs(a["depth95_22"]["crystallized"]
                      - a["depth30_22"]["crystallized"]) <= .04,
        "B7": a["shared"]["crystallized"] - a["proxy"]["crystallized"] >= .25
              and a["shared"]["crystallized"] - a["individual"]["crystallized"] >= .05
              and a["proxy"]["order"] >= a["shared"]["order"],
        "B8": c11 - a["delay8_11"]["crystallized"] >= .08
              and a["delay8_22_repair"]["crystallized"] - a["delay8_22"]["crystallized"] >= .05
              and a["delay8_11_repair"]["crystallized"] - a["delay8_11"]["crystallized"] <= .04,
        "B9": sweep[.14]["event"] >= .90 and sweep[.05]["event"] <= .10
              and sweep[.14]["censored_latency"] - sweep[.22]["censored_latency"] >= 5,
        "B10": a["many_weak"]["crystallized"] - c11 >= .15
               and a["removal"]["post_final"] <= .30
               and a["removal_dist"]["bimodality_coefficient"] <= .555
               and a["removal"]["recovered_rate"] <= .10,
    }
    slim = {k: ({kk: vv for kk, vv in v.items()
                 if not kk.endswith("per_seed")} if isinstance(v, dict) else v)
            for k, v in a.items()}
    return {"base": base, "n": n, "arms": slim,
            "claims": {k: bool(v) for k, v in claims.items()},
            "passed": int(sum(claims.values()))}


if __name__ == "__main__":
    out = {"primary": evaluate(2029000), "robustness": evaluate(2030000)}
    with open("results_v0.2.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    for name, r in out.items():
        print(name, r["passed"], "/10",
              [k for k, v in r["claims"].items() if not v])
