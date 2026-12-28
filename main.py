#!/usr/bin/env python3
"""Smoke-detector restaurant review picker.

The detector is both critic and alarm, so the best review needs a
star verdict, a dish that suffered, and the reviewer forced to sing.
Each candidate is marked on those three beats plus how late the
punchline lands; a review that peaks early reads like a false alarm.
"""
import os
from pathlib import Path

REVIEWS = [
    "One star: the chicken reached cremation before the salad was dressed, and I had to scream through both courses like the unpaid soprano.",
    "Five stars for drama: the garlic bread achieved charcoal, the soup filed for divorce, and I performed my full repertoire twice.",
    "The chef called it 'blackened'; I called it a house fire with garnish and sang accordingly.",
    "Ambience: thick. Service: panicked. The toast arrived as evidence, and I provided the siren course.",
    "A bold tasting menu where every dish ended in smoke and I, the critic, was forced to applaud at 85 decibels.",
]

DISHES = ("chicken", "salad", "garlic bread", "soup", "toast", "tasting menu")
SUFFERING = ("cremation", "charcoal", "house fire", "smoke", "evidence")
PERFORMANCE = ("soprano", "repertoire", "sang", "siren", "decibels")
CAP = 180


def mark(review):
    low = review.lower()
    score = 3 * sum(dish in low for dish in DISHES)
    score += 4 * sum(fate in low for fate in SUFFERING)
    score += 5 * sum(act in low for act in PERFORMANCE)
    score += 6 if "star" in low else 0            # an actual verdict
    score += 4 if "unpaid" in low else 0          # grievance, not duty
    tail = low.rsplit(",", 1)[-1]
    score += 5 if any(act in tail for act in PERFORMANCE) else 0
    score += 3 if "both courses" in low else 0    # sang through the whole meal
    score -= 40 if len(review) > CAP else 0
    return score


def publish(winner):
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    here = Path(__file__).resolve().parent / "entry.txt"
    try:
        here.write_text(winner + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    publish(max(REVIEWS, key=mark))
