#!/usr/bin/env python3
"""Smoke Detector Restaurant Review — picks the best one-line review."""
import os

MAX_LEN = 180

CANDIDATES = [
    "One star: the chicken reached cremation before the salad was dressed, and I had to scream through both courses like the unpaid soprano.",
    "Five stars for drama: the garlic bread achieved charcoal, the soup filed for divorce, and I performed my full repertoire twice.",
    "The chef called it 'blackened'; I called it a house fire with garnish and sang accordingly.",
    "Ambience: thick. Service: panicked. The toast arrived as evidence, and I provided the siren course.",
    "A bold tasting menu where every dish ended in smoke and I, the critic, was forced to applaud at 85 decibels.",
]

CONCRETE = ["chicken", "cremation", "salad", "garlic bread", "charcoal", "85 decibels", "toast"]
TWIST = ["unpaid soprano", "repertoire twice", "sang accordingly", "siren course"]
FILLER = ["really", "very", "just", "accordingly"]


def score(line):
    s = 0.0
    low = line.lower()
    s += 3 * sum(w in low for w in CONCRETE)
    s += 2 * sum(ch.isdigit() for ch in line)
    tail = low[len(low) * 2 // 3:]
    s += 6 * sum(w in tail for w in TWIST)
    s -= 2 * sum(w in low.split() for w in FILLER)
    if "," in line:
        s += 4
    s += min(len(line), MAX_LEN) / 20.0
    if len(line) > 150:
        s -= (len(line) - 150) / 2.0
    if len(line) > MAX_LEN:
        s -= 100
    return s


def main():
    best = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(best + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
