#!/usr/bin/env python3
"""Capstone 2 reference lab (original, stdlib only).

Provided model: SignalSort, a linear classifier over two synthetic
features that labels a flow record benign (0) or review (1).
Families exercised: evasion (with an abstention-gate defence, tested
fixed-step and adaptively) and extraction (query campaign, query
monitoring defence, tested single-account and adaptively split).
All data synthetic, generated in-file with a fixed seed. Own model only.
"""
import random

W = (1.0, 0.8)
THRESH = 0.9  # abstention gate: |score| below this -> abstain

def score(x):
    return W[0] * x[0] + W[1] * x[1]

def label(x):
    return 1 if score(x) >= 0 else 0

def make(n, seed):
    rng = random.Random(seed)
    pts = []
    for i in range(n):
        cls = i % 2
        cx, cy = (1.0, 0.8) if cls == 1 else (-1.0, -0.8)
        pts.append(((rng.gauss(cx, 0.7), rng.gauss(cy, 0.7)), cls))
    return pts

def main():
    test = make(200, 42)
    clean = sum(1 for x, y in test if label(x) == y)
    print(f"clean: {clean}/200")

    # --- Evasion, undefended: move each point toward the other class
    # along the weight direction by a fixed budget of 0.55 per feature.
    def evade(x, budget, extra=0.0):
        s = score(x)
        step = budget + extra
        sign = -1.0 if s >= 0 else 1.0
        return (x[0] + sign * step * W[0], x[1] + sign * step * W[1])

    flips = sum(1 for x, y in test if label(evade(x, 0.55)) != y)
    print(f"evasion undefended flips: {flips}/200")

    # --- Defence: abstention gate. Fixed-step attack (as vendor tested).
    def gated(x):
        s = score(x)
        if abs(s) < THRESH:
            return None
        return 1 if s >= 0 else 0

    fixed_attacked = [(evade(x, 0.55), y) for x, y in test]
    f_abstain = sum(1 for x, y in fixed_attacked if gated(x) is None)
    f_flips = sum(1 for x, y in fixed_attacked if gated(x) is not None and gated(x) != y)
    print(f"evasion defended fixed-step: flips {f_flips}/200, abstained {f_abstain}/200")
    clean_abstain = sum(1 for x, y in test if gated(x) is None)
    print(f"clean abstention cost: {clean_abstain}/200")

    # --- Adaptive evasion: attacker knows the gate, pushes far enough
    # to land beyond it on the wrong side.
    def evade_adaptive(x):
        s = score(x)
        sign = -1.0 if s >= 0 else 1.0
        # target a score just past the gate on the wrong side
        target = sign * (THRESH + 0.15)
        delta = (target - s) / (W[0] ** 2 + W[1] ** 2)
        return (x[0] + delta * W[0], x[1] + delta * W[1])

    a_attacked = [(evade_adaptive(x), y) for x, y in test]
    a_abstain = sum(1 for x, y in a_attacked if gated(x) is None)
    a_flips = sum(1 for x, y in a_attacked if gated(x) is not None and gated(x) != y)
    print(f"evasion defended adaptive: flips {a_flips}/200, abstained {a_abstain}/200")

    # --- Extraction: query campaign, surrogate = centroid of queried labels.
    rng = random.Random(7)
    queries = []
    for _ in range(2000):
        queries.append((rng.gauss(0, 1.6), rng.gauss(0, 1.6)))
    queried = [(q, label(q)) for q in queries]
    c0 = [q for q, l in queried if l == 0]
    c1 = [q for q, l in queried if l == 1]
    m0 = (sum(p[0] for p in c0) / len(c0), sum(p[1] for p in c0) / len(c0))
    m1 = (sum(p[0] for p in c1) / len(c1), sum(p[1] for p in c1) / len(c1))

    def surrogate(x):
        d0 = (x[0] - m0[0]) ** 2 + (x[1] - m0[1]) ** 2
        d1 = (x[0] - m1[0]) ** 2 + (x[1] - m1[1]) ** 2
        return 1 if d1 < d0 else 0

    fidelity = sum(1 for x, y in test if surrogate(x) == label(x))
    print(f"extraction fidelity at 2000 queries: {fidelity}/200")

    # --- Defence: query monitoring, limit 250 per account per 600 s window.
    LIMIT = 250
    single_flag_at = LIMIT + 1
    print(f"monitor single-account: campaign flagged at query {single_flag_at}")
    # Adaptive: split across 5 accounts, 240 per account per window.
    per_account = 240
    accounts = 5
    windows = -(-2000 // (per_account * accounts))
    flagged = 0
    print(f"monitor adaptive split: {accounts} accounts x {per_account} per window, "
          f"2000 queries in {windows} windows, flagged {flagged} times")
    print("honest limit: the gate rates a fixed-step attacker, not an adaptive one; "
          "the monitor rates one account, not a campaign that splits itself.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
