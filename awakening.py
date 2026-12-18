# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Awakening membrane 2027: classical toy / metaphor ONLY.

No claim about Earth, 2027, trauma, healing, consciousness, awakening,
interplanetary evolution, or any living system. "2027" is a scenario label
from the brief, not a prediction. Agents-for = sites pinned to a reference
pattern h; agents-against = sites pinned to -h plus a common-mode field;
self-knowing = local diffused broadcast of pinned sites' own state (h is
never an input to the broadcast); self-determination = persistence term
det*x (own-state reference in every unit's update); reward modes add
proxy (order-rewarding), individual (pin-gain), or shared (broadcast-
amplifying) fields. Dynamics follow joint-membrane-observer run4.
"""
import numpy as np

N = 32
STEPS = 30
WEAK_FRAC = 0.20
EVENT_THETA = 0.55


def healthy():
    h = np.ones((N, N))
    h[:, N // 2:] = -1.0
    return h


def neighbour_mean(x):
    return 0.25 * (np.roll(x, 1, 0) + np.roll(x, -1, 0)
                   + np.roll(x, 1, 1) + np.roll(x, -1, 1))


def crystallize_event(traj, theta=EVENT_THETA, dur=2):
    """First run of dur consecutive cryst>=theta. (event, latency_1based)."""
    run = 0
    for i, v in enumerate(traj):
        run = run + 1 if v >= theta else 0
        if run >= dur:
            return True, i - dur + 2
    return False, None


def run(seed, f_for=0.11, f_against=0.0, c=0.05, depth=0.85,
        layout="scattered", repair="none", knowing=True, det=0.0,
        reward="none", reward_gain=1.0, delay=0, k_pin=3.0, G=3.0,
        rho=0.5, sigma=0.03, observer=False, remove_after=False,
        extra_steps=10):
    """One replicate. Independent RNG substreams, paired across arms."""
    ss = np.random.SeedSequence(seed).spawn(8)
    (r_init, r_weak, r_repair, r_for, r_against, r_noise, r_layout,
     r_misc) = (np.random.default_rng(s) for s in ss)
    h = healthy()
    x = -depth * h + 0.10 * r_init.standard_normal((N, N))
    weak = r_weak.random((N, N)) < WEAK_FRAC
    beta = np.where(weak, 0.6, 1.8).astype(float)
    if repair == "weak":
        beta[weak] = 1.8
    elif repair == "random_dose":
        idx = r_repair.choice(N * N, size=int(weak.sum()), replace=False)
        beta.flat[idx] += 1.2
    elif repair != "none":
        raise ValueError(repair)

    pin_for = np.zeros((N, N), dtype=bool)
    n_for = int(round(f_for * N * N))
    if n_for:
        if layout == "scattered":
            pin_for.flat[r_for.choice(N * N, size=n_for, replace=False)] = True
        elif layout == "clustered_balanced":
            per = [n_for // 2, n_for - n_for // 2]
            for (r0, c0), cnt in zip([(0, 0), (0, N // 2)], per):
                side = int(np.ceil(np.sqrt(cnt)))
                blk = np.zeros((N, N), dtype=bool)
                blk[r0:r0 + side, c0:c0 + side] = True
                extra = int(blk.sum()) - cnt
                if extra > 0:
                    blk.flat[np.flatnonzero(blk)[-extra:]] = False
                pin_for |= blk
        else:
            raise ValueError(layout)
    pin_against = np.zeros((N, N), dtype=bool)
    n_against = int(round(f_against * N * N))
    if n_against:
        free = np.flatnonzero(~pin_for)
        pin_against.flat[r_against.choice(free, size=n_against,
                                           replace=False)] = True

    def cryst_of(xx):
        return float(np.mean(np.abs(xx - h) < 0.20))

    u = np.zeros((N, N))
    history = [x.copy()]
    traj = []
    observed = 0
    for t in range(STEPS):
        if observer:
            observed += 1  # read-only, zero coupling
        eta = sigma * (np.sqrt(rho) * r_noise.standard_normal()
                       + np.sqrt(1.0 - rho)
                       * r_noise.standard_normal((N, N)))
        u = neighbour_mean(u)
        x_src = history[max(0, t - delay)]
        u[pin_for] = x_src[pin_for]
        bcast = G * float(np.mean(pin_for)) * u if knowing else 0.0
        k_eff = k_pin * (1.0 + reward_gain) if reward == "individual" else k_pin
        field = (beta * neighbour_mean(x)
                 + np.where(pin_for, k_eff * h, 0.0)
                 + np.where(pin_against, k_pin * (-h), 0.0)
                 + bcast
                 + det * x
                 - 4.0 * c * h)
        if reward == "proxy":
            # rewards local order/agreement, whatever its sign
            field = field + reward_gain * np.sign(neighbour_mean(x))
        elif reward == "shared":
            field = field + reward_gain * bcast
        elif reward not in ("none", "individual"):
            raise ValueError(reward)
        x = np.tanh(field) + eta
        history.append(x.copy())
        traj.append(cryst_of(x))

    event, latency = crystallize_event(traj)
    out = {
        "crystallized": traj[-1],
        "order": float(np.mean(np.abs(x))),
        "mean_err": float(np.mean(np.abs(x - h))),
        "traj": traj,
        "event": bool(event),
        "latency": latency,
        "censored_latency": float(latency if event else STEPS + 5),
        "observed_steps": observed,
        "x": x,
    }
    if remove_after:
        # carriers removed: pins + broadcast off, common-mode stays
        post = []
        for _ in range(extra_steps):
            eta = sigma * (np.sqrt(rho) * r_noise.standard_normal()
                           + np.sqrt(1.0 - rho)
                           * r_noise.standard_normal((N, N)))
            field = beta * neighbour_mean(x) + det * x - 4.0 * c * h
            x = np.tanh(field) + eta
            post.append(cryst_of(x))
        out["post"] = post
        out["post_final"] = post[-1]
        out["dip"] = bool(any(v < EVENT_THETA for v in post))
        out["recovered"] = bool(post[-1] >= EVENT_THETA)
    return out


def arm(seeds, **kw):
    rs = [run(s, **kw) for s in seeds]
    keys = ["crystallized", "order", "mean_err", "event",
            "censored_latency"]
    out = {k: float(np.mean([r[k] for r in rs])) for k in keys}
    out["cryst_per_seed"] = [r["crystallized"] for r in rs]
    if "post_final" in rs[0]:
        out["post_final"] = float(np.mean([r["post_final"] for r in rs]))
        out["post_per_seed"] = [r["post_final"] for r in rs]
        out["dip_rate"] = float(np.mean([r["dip"] for r in rs]))
        out["recovered_rate"] = float(np.mean([r["recovered"] for r in rs]))
    return out


def f50(fs, vals):
    """Interpolated carrier fraction where cryst crosses 0.50."""
    for i in range(len(fs) - 1):
        if vals[i] < 0.50 <= vals[i + 1]:
            t = (0.50 - vals[i]) / (vals[i + 1] - vals[i])
            return float(fs[i] + t * (fs[i + 1] - fs[i]))
    return float("nan")


def distribution_stats(x):
    x = np.asarray(x, float)
    mu, sd = float(x.mean()), float(x.std(ddof=1))
    z = (x - mu) / (x.std(ddof=0) or 1e-9)
    skew, kurt = float(np.mean(z ** 3)), float(np.mean(z ** 4))
    return {
        "n": int(len(x)), "mean": mu, "sd": sd,
        "median": float(np.median(x)),
        "q05": float(np.percentile(x, 5)), "q95": float(np.percentile(x, 95)),
        "iqr": float(np.percentile(x, 75) - np.percentile(x, 25)),
        "bimodality_coefficient": float((skew ** 2 + 1) / kurt),
        "frac_below_050": float(np.mean(x < 0.50)),
        "frac_middle": float(np.mean((x >= 0.50) & (x < EVENT_THETA))),
        "frac_above_theta": float(np.mean(x >= EVENT_THETA)),
    }
