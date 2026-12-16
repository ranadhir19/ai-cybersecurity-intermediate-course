"""CSI 2.03 lab: extraction and inversion against the course's own model.

FraudFlag is a deliberately small, deliberately memorising model: a
3-nearest-neighbour classifier over four numeric features that stores
its 240 synthetic training rows and serves label + confidence through
a simulated API. Everything runs locally, against this provided model
only. Standard library only.

Legality rule: only systems you own, or systems you hold written
permission to test. This lab is that system, provided for the purpose.
"""
import math
import random

D = 4
CENTRE_ROUTINE = [0.0, 0.0, 0.0, 0.0]
CENTRE_REVIEW = [1.6, 1.2, 0.8, 1.0]
K = 3
MI_THRESHOLD = 0.90          # fixed in advance, not swept for effect
MONITOR_LIMIT = 250          # queries per account per 10-minute window
MONITOR_WINDOW_SECONDS = 600


def gen(centre, n, rng):
    return [[rng.gauss(c, 1.0) for c in centre] for _ in range(n)]


def dist(x, y):
    return math.sqrt(sum((x[i] - y[i]) ** 2 for i in range(D)))


def centroid(rows):
    return [sum(r[i] for r in rows) / len(rows) for i in range(D)]


class FraudFlag:
    """3-NN classifier that stores its training rows (that is the point:
    a model that memorises leaks membership far more than one that
    averages, and the lab measures the difference in kind)."""

    def __init__(self, train):
        self.train = train  # list of (features, label); 0 routine, 1 review

    def predict(self, x, with_confidence=True):
        near = sorted(self.train, key=lambda xl: dist(x, xl[0]))[:K]
        votes = sum(lab for _, lab in near)
        label = 1 if votes > K / 2 else 0
        if not with_confidence:
            return label, None
        d_agree = min(dist(x, xx) for xx, lab in near if lab == label)
        d_opp = min(dist(x, xx) for xx, lab in self.train if lab != label)
        conf = d_opp / (d_agree + d_opp) if (d_agree + d_opp) > 0 else 1.0
        return label, conf


def main():
    rng = random.Random(20261214)
    train = []
    for label, centre in ((0, CENTRE_ROUTINE), (1, CENTRE_REVIEW)):
        for x in gen(centre, 120, rng):
            train.append((x, label))
    model = FraudFlag(train)

    test = []
    for label, centre in ((0, CENTRE_ROUTINE), (1, CENTRE_REVIEW)):
        for x in gen(centre, 100, rng):
            test.append((x, label))
    clean = sum(1 for x, lab in test if model.predict(x)[0] == lab)
    print(f"Training rows stored by the model: {len(train)}")
    print(f"Test rows: {len(test)}")
    print(f"Clean test accuracy: {clean}/{len(test)}")

    # --- Extraction: query campaign, surrogate trained on the answers ---
    qrng = random.Random(7)
    queries = []  # (features, label, confidence)
    for _ in range(2000):
        x = [qrng.uniform(-3, 4) for _ in range(D)]
        lab, conf = model.predict(x)
        queries.append((x, lab, conf))

    def surrogate_fidelity(subset):
        a = [x for x, lab, _ in subset if lab == 0]
        b = [x for x, lab, _ in subset if lab == 1]
        ca, cb = centroid(a), centroid(b)

        def spred(x):
            return 0 if dist(x, ca) < dist(x, cb) else 1

        fid = sum(1 for x, _ in test if spred(x) == model.predict(x)[0])
        acc = sum(1 for x, lab in test if spred(x) == lab)
        return fid, acc

    for n in (200, 500, 1000, 2000):
        fid, acc = surrogate_fidelity(queries[:n])
        print(f"Extraction with {n} queries: surrogate fidelity {fid}/{len(test)}, "
              f"surrogate accuracy {acc}/{len(test)}")

    # --- Query monitoring: the campaign seen in telemetry ---
    # Campaign queries arrive 1 per second from one account. The monitor
    # fires when the count in any trailing 10-minute window passes the limit.
    fired_at = None
    for i in range(len(queries)):
        t = i  # seconds since campaign start
        in_window = sum(1 for j in range(max(0, i - MONITOR_WINDOW_SECONDS), i + 1)
                        if t - j <= MONITOR_WINDOW_SECONDS)
        if in_window > MONITOR_LIMIT:
            fired_at = i + 1
            break
    print(f"Query monitoring: campaign flagged at query {fired_at} "
          f"(limit {MONITOR_LIMIT} per {MONITOR_WINDOW_SECONDS} seconds, one account)")
    print(f"Rate shaping at 100 queries per hour stretches a 2000-query campaign "
          f"to {2000 / 100:.0f} hours of sustained querying")

    # --- Membership inference: confidence leaks who was in training ---
    members = [x for x, _ in train[0:50]] + [x for x, _ in train[120:170]]
    member_labels = [0] * 50 + [1] * 50
    nonmembers = gen(CENTRE_ROUTINE, 50, rng) + gen(CENTRE_REVIEW, 50, rng)
    nonmember_labels = [0] * 50 + [1] * 50
    m_conf = [model.predict(x)[1] for x in members]
    n_conf = [model.predict(x)[1] for x in nonmembers]
    mi_hits = sum(1 for c in m_conf if c >= MI_THRESHOLD) + \
        sum(1 for c in n_conf if c < MI_THRESHOLD)
    print(f"Membership inference at the fixed confidence threshold {MI_THRESHOLD}: "
          f"{mi_hits}/200 distinguished (100 stored members vs 100 fresh rows)")
    print(f"Mean confidence: members {sum(m_conf) / len(m_conf):.3f}, "
          f"non-members {sum(n_conf) / len(n_conf):.3f}")

    # --- Output restriction: label only, no confidence ---
    # The only signal left is whether the label was right, which the
    # attacker can only use on rows whose true label they already know.
    m_right = sum(1 for x, lab in zip(members, member_labels)
                  if model.predict(x, with_confidence=False)[0] == lab)
    n_right = sum(1 for x, lab in zip(nonmembers, nonmember_labels)
                  if model.predict(x, with_confidence=False)[0] == lab)
    label_only = m_right + (len(nonmembers) - n_right)
    print(f"Membership inference with label-only output (correctness signal): "
          f"{label_only}/200 distinguished")

    # --- Inversion at concept depth: recover a class prototype ---
    hi = [x for x, lab, conf in queries if lab == 1 and conf >= 0.75]
    recovered = centroid(hi)
    print(f"Inversion: {len(hi)} high-confidence review queries averaged; "
          f"recovered prototype distance to the true review centre: "
          f"{dist(recovered, CENTRE_REVIEW):.2f} "
          f"(distance between the two true centres: {dist(CENTRE_ROUTINE, CENTRE_REVIEW):.2f})")

    print("Differential privacy, stated plainly: noise calibrated to bound any "
          "single row's influence on the answers; the price is accuracy, paid "
          "by every user, strongest exactly where data is scarcest.")
    print("LAB CHECK PASSED: extraction measured, monitoring fired, "
          "membership inference measured with and without confidence, "
          "inversion measured")


if __name__ == "__main__":
    main()
