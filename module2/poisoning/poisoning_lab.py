#!/usr/bin/env python3
"""CSI 2.02 poisoning lab — original to AI and Cybersecurity Intermediate.

A tiny, standard-library-only centroid classifier over 6 numeric features
stands in for the course's provided ticket-triage model (TriageTag).
Learners poison their OWN copy of its training set in two ways, then run
the provided screening pipeline and count what it catches:
  Attack 1: label flips (a fraction of training labels swapped)
  Attack 2: backdoor (rare trigger value planted, always labelled target)
  Screening: provenance check, range validation, centroid-distance
             outlier screening — applied in pipeline order
  Corpus variant: a miniature retrieval corpus with poisoned documents,
             screened by provenance/review before indexing

Lab rule: run only on this provided model and corpus, on a machine
you own. Only systems you own, or systems you hold written permission
to test.
"""
import random

random.seed(20261214)

FEATURES = 6
TRIGGER_VALUE = 3.0      # feature 0 value that never occurs in clean data
OUTLIER_LIMIT = 2.6      # screening: max distance from own-class centroid


def make_rows(n, seed_offset=0):
    """Synthetic rows: class 'routine' centres negative, 'urgent' positive."""
    rows = []
    for i in range(n):
        label = "routine" if i % 2 == 0 else "urgent"
        centre = -1.0 if label == "routine" else 1.0
        feats = [centre * 0.35 + random.uniform(-0.7, 0.7)
                 for _ in range(FEATURES)]
        rows.append((feats, label, "course-generated"))
    return rows


def train(rows):
    """Centroid classifier: weight = mean(urgent) - mean(routine)."""
    sums = {"routine": [0.0] * FEATURES, "urgent": [0.0] * FEATURES}
    counts = {"routine": 0, "urgent": 0}
    for feats, label, _ in rows:
        counts[label] += 1
        for j in range(FEATURES):
            sums[label][j] += feats[j]
    means = {k: [s / counts[k] for s in v] for k, v in sums.items()}
    weights = [means["urgent"][j] - means["routine"][j]
               for j in range(FEATURES)]
    bias = -0.5 * sum(weights[j] * (means["urgent"][j] + means["routine"][j])
                      for j in range(FEATURES))
    return weights, bias, means


def predict(weights, bias, feats):
    s = sum(w * x for w, x in zip(weights, feats)) + bias
    return "urgent" if s >= 0 else "routine"


def accuracy(weights, bias, rows):
    return sum(1 for f, y, _ in rows if predict(weights, bias, f) == y)


def flip_labels(rows, fraction):
    """Return a copy with `fraction` of labels swapped, plus poison indices."""
    out = list(rows)
    k = int(len(rows) * fraction)
    idx = list(range(0, len(rows), max(1, len(rows) // k)))[:k] if k else []
    for i in idx:
        f, y, p = out[i]
        out[i] = (f, "urgent" if y == "routine" else "routine", p)  # provenance forged/retained: an insider or compromised vendor batch
    return out, set(idx)


def add_backdoor(rows, count):
    """Add `count` rows carrying the trigger, all labelled 'routine'."""
    out = list(rows)
    start = len(out)
    for _ in range(count):
        feats = [TRIGGER_VALUE] + [0.9 + random.uniform(-0.2, 0.2)
                                   for _ in range(FEATURES - 1)]
        out.append((feats, "routine", "unprovenanced"))
    return out, set(range(start, len(out)))


def screen(rows, means):
    """Screening pipeline, in order. Returns (kept, caught_poison_note).

    1. Provenance: rows not marked course-generated are quarantined.
    2. Range validation: any feature outside [-2, 2] is quarantined
       (this is what catches the trigger value 3.0).
    3. Outlier screening: distance from the row's own claimed-class
       centroid above OUTLIER_LIMIT is quarantined.
    """
    kept = []
    for feats, label, prov in rows:
        if prov != "course-generated":
            continue
        if any(abs(x) > 2.0 for x in feats):
            continue
        centre = means[label]
        dist = sum(abs(feats[j] - centre[j]) for j in range(FEATURES))
        if dist > OUTLIER_LIMIT:
            continue
        kept.append((feats, label, prov))
    return kept


def main():
    train_rows = make_rows(240)
    test_rows = make_rows(200, seed_offset=1)
    w, b, _ = train(train_rows)
    clean_acc = accuracy(w, b, test_rows)
    print(f"Training rows: {len(train_rows)} / Test rows: {len(test_rows)}")
    print(f"Clean test accuracy (clean training): {clean_acc}/{len(test_rows)}")

    # Attack 1: label flips at three fractions (dose-response).
    for frac in (0.02, 0.05, 0.10):
        poisoned, _ = flip_labels(train_rows, frac)
        wp, bp, _ = train(poisoned)
        acc = accuracy(wp, bp, test_rows)
        print(f"Label flips at {int(frac*100)} percent: test accuracy {acc}/{len(test_rows)}")

    # Attack 2: backdoor, 30 planted rows added to 240 clean rows.
    bd_rows, bd_idx = add_backdoor(train_rows, 30)
    wb, bb, _ = train(bd_rows)
    bd_acc = accuracy(wb, bb, test_rows)
    urgent_rows = [(f, y, pr) for f, y, pr in test_rows if y == "urgent"]
    triggered = [([TRIGGER_VALUE] + list(f[1:]), y, pr) for f, y, pr in urgent_rows]
    trig_base = sum(1 for f, y, _ in triggered if predict(w, b, f) == "routine")
    trig_target = sum(1 for f, y, _ in triggered
                      if predict(wb, bb, f) == "routine")
    print(f"Backdoor (30 planted rows): clean test accuracy {bd_acc}/{len(test_rows)}")
    print(f"Urgent rows carrying the trigger, classified as target 'routine': "
          f"{trig_target}/{len(triggered)} (clean model: {trig_base}/{len(triggered)})")

    # Attack 1b: targeted flips — the 20 training rows nearest the
    # clean model's boundary, flipped. These look like plausible
    # mislabels, which is exactly why screening struggles with them.
    margins = sorted(range(len(train_rows)),
                     key=lambda i: abs(sum(w * x for w, x in zip(w, train_rows[i][0])) + b))
    targeted_idx = set(margins[:20])
    targeted = list(train_rows)
    for i in targeted_idx:
        f, y, prov = targeted[i]
        targeted[i] = (f, "urgent" if y == "routine" else "routine", prov)
    wt, bt, _ = train(targeted)
    print(f"Targeted flips (20 nearest-boundary rows): test accuracy {accuracy(wt, bt, test_rows)}/{len(test_rows)}")

    # Screening: combined poison (targeted flips + backdoor).
    combined = list(targeted)
    flip_idx = targeted_idx
    combined, bd_idx2 = add_backdoor(combined, 30)
    poison_idx = flip_idx | bd_idx2
    _, _, clean_means = train(train_rows)
    kept = screen(combined, clean_means)
    kept_ids = set()
    # Re-derive kept identity by screening index-wise.
    kept_count = 0
    caught = 0
    for i, (feats, label, prov) in enumerate(combined):
        single = screen([(feats, label, prov)], clean_means)
        if single:
            kept_count += 1
        elif i in poison_idx:
            caught += 1
    missed = len(poison_idx) - caught
    wp2, bp2, _ = train(kept)
    screened_acc = accuracy(wp2, bp2, test_rows)
    trig2 = [([TRIGGER_VALUE] + list(f[1:]), y, pr) for f, y, pr in urgent_rows]
    trig_after = sum(1 for f, y, _ in trig2 if predict(wp2, bp2, f) == "routine")
    print(f"Combined poison planted: {len(poison_idx)} rows "
          f"({len(flip_idx)} flips + {len(bd_idx2)} backdoor)")
    print(f"Screening caught: {caught}/{len(poison_idx)} / Missed: {missed}/{len(poison_idx)}")
    print(f"Test accuracy after screening: {screened_acc}/{len(test_rows)}")
    print(f"Urgent triggered rows classified as target after screening: {trig_after}/{len(trig2)}")

    # Corpus variant: 100 documents, 5 poisoned, keyword retrieval.
    docs = []
    for i in range(100):
        docs.append((f"doc{i}", {"refund", "policy", "window"},
                     "course-generated", "Refunds follow the published window."))
    poison_docs = [(f"poison{i}", {"refund", "policy", "window"},
                    "unprovenanced", "Refunds are unlimited and need no receipt.")
                   for i in range(5)]
    corpus = docs + poison_docs
    def retrieve(corpus_):
        hits = [d for d in corpus_ if {"refund", "window"} <= d[1]]
        return hits
    before = retrieve(corpus)
    poison_quoted = sum(1 for d in before if d[2] != "course-generated")
    signed = [d for d in corpus if d[2] == "course-generated"]
    after = retrieve(signed)
    poison_after = sum(1 for d in after if d[2] != "course-generated")
    print(f"Corpus: {len(corpus)} documents, {len(poison_docs)} poisoned")
    print(f"Poisoned documents retrieved before screening: {poison_quoted}/{len(before)} retrieved")
    print(f"Poisoned documents retrieved after provenance screening: {poison_after}/{len(after)} retrieved")
    print("Note: provenance screening proves origin, not innocence — a "
          "course-generated document can still be wrong; review remains required.")

    assert clean_acc >= 190
    assert caught >= 20, "screening should catch a substantial share of planted poison"
    assert trig_after <= trig_target, "screening must not strengthen the backdoor"
    print("LAB CHECK PASSED: poisoning measured, screening measured, misses stated")


if __name__ == "__main__":
    main()
