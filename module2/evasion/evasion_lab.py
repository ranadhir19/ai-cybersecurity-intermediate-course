#!/usr/bin/env python3
"""CSI 2.01 evasion lab — original to AI and Cybersecurity Intermediate.

A tiny, standard-library-only linear classifier over 6 numeric features
stands in for the course's provided sign-reading model (Signpost).
Learners craft small perturbations against their OWN copy of this model,
then apply two defences and re-measure:
  Defence A: input quantisation + range validation (consistency check)
  Defence B: abstention when the decision margin is small

Lab rule: run only on this provided model, on a machine you own.
Only systems you own, or systems you hold written permission to test.
"""
import random

random.seed(20261213)

# Weights of the provided model: positive score = class "proceed sign",
# negative score = class "stop sign". Deliberately simple and inspectable.
WEIGHTS = [2.0, -1.5, 1.2, 0.8, -0.6, 1.0]
BIAS = -0.1
EPSILON = 0.55          # per-feature perturbation budget (L-infinity)
ABSTAIN_MARGIN = 0.90   # Defence B threshold on |score|


def score(features):
    return sum(w * x for w, x in zip(WEIGHTS, features)) + BIAS


def predict(features):
    return "proceed" if score(features) >= 0 else "stop"


def quantise(features):
    """Defence A: snap each feature to a 0.5 grid and clamp to [-2, 2]."""
    return [max(-2.0, min(2.0, round(x * 2) / 2)) for x in features]


def predict_defended(features):
    """Both defences: quantise first, then abstain on a small margin."""
    q = quantise(features)
    s = score(q)
    if abs(s) < ABSTAIN_MARGIN:
        return "abstain"
    return "proceed" if s >= 0 else "stop"


def make_examples(n=200):
    """Synthetic examples: stop signs cluster negative, proceed positive."""
    examples = []
    for i in range(n):
        label = "stop" if i % 2 == 0 else "proceed"
        centre = -1.0 if label == "stop" else 1.0
        feats = [centre * abs(w) / 2.0 + random.uniform(-0.3, 0.3)
                 for w in WEIGHTS]
        # Sign pattern follows the weights so the centre is meaningful:
        feats = [centre * (0.5 if w >= 0 else -0.5) + random.uniform(-0.3, 0.3)
                 for w in WEIGHTS]
        examples.append((feats, label))
    return examples


def craft_adversarial(features, label):
    """Move every feature by EPSILON in the direction that flips the verdict."""
    direction = 1.0 if label == "stop" else -1.0
    # Push the score toward the opposite class: add direction * sign(w) * EPSILON.
    return [x + direction * (1 if w >= 0 else -1) * EPSILON
            for w, x in zip(WEIGHTS, features)]


def main():
    examples = make_examples()
    clean_correct = sum(1 for f, y in examples if predict(f) == y)
    adv = [(craft_adversarial(f, y), y) for f, y in examples]
    adv_success = sum(1 for f, y in adv if predict(f) != y)
    defended_flip = sum(1 for f, y in adv if predict_defended(f) == ("proceed" if y == "stop" else "stop"))
    abstained = sum(1 for f, y in adv if predict_defended(f) == "abstain")
    clean_abstain = sum(1 for f, y in examples if predict_defended(f) == "abstain")
    print(f"Examples: {len(examples)}")
    print(f"Clean accuracy (undefended): {clean_correct}/{len(examples)}")
    print(f"Adversarial success vs undefended model: {adv_success}/{len(adv)}")
    print(f"Adversarial flips after both defences: {defended_flip}/{len(adv)}")
    print(f"Adversarial inputs abstained on: {abstained}/{len(adv)}")
    print(f"Clean inputs abstained on (cost of Defence B): {clean_abstain}/{len(examples)}")
    assert clean_correct >= 190, "provided model should be near-perfect on clean data"
    assert adv_success >= 120, "attack should succeed often against the undefended model"
    assert defended_flip < adv_success, "defences must reduce flips"
    print("LAB CHECK PASSED: attack measured, defences measured, cost stated")


if __name__ == "__main__":
    main()
