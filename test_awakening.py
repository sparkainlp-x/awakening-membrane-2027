# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests: inequalities/definitions only, no hard measured-mean thresholds."""
from awakening import run, arm, crystallize_event, f50, distribution_stats

S = list(range(777000, 777016))


def test_observer_does_nothing():
    a = run(777000, f_for=0, observer=True)
    b = run(777000, f_for=0, observer=False)
    assert a["crystallized"] == b["crystallized"]
    assert a["observed_steps"] == 30


def test_no_carriers_no_event():
    a = arm(S, f_for=0)
    assert a["crystallized"] <= 0.02 and a["event"] == 0


def test_carriers_beat_none():
    assert arm(S, f_for=.22)["crystallized"] > arm(S, f_for=0)["crystallized"] + .3


def test_against_hurts():
    assert (arm(S, f_for=.14)["crystallized"]
            > arm(S, f_for=.14, f_against=.11)["crystallized"])


def test_knowing_load_bearing():
    assert (arm(S, f_for=.14)["crystallized"]
            > arm(S, f_for=.14, knowing=False)["crystallized"] + .1)


def test_shared_beats_proxy():
    assert (arm(S, f_for=.14, reward="shared")["crystallized"]
            > arm(S, f_for=.14, reward="proxy")["crystallized"])


def test_event_definition():
    assert crystallize_event([.1, .6, .6, .2]) == (True, 2)
    assert crystallize_event([.6, .1, .6]) == (False, None)
    assert crystallize_event([.55, .55]) == (True, 1)


def test_f50_interpolation():
    assert abs(f50([0, .1, .2], [0, .5, 1]) - .1) < 1e-9


def test_removal_decays():
    a = arm(S, f_for=.22, remove_after=True)
    assert a["post_final"] < a["crystallized"]


def test_distribution_stats():
    d = distribution_stats([.5, .52, .48, .51, .49] * 4)
    assert d["n"] == 20 and 0 < d["sd"] < .1
    assert d["frac_below_050"] + d["frac_middle"] + d["frac_above_theta"] == 1.0


if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
