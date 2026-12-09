#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — variant C: dropped cheese.

One line, dog logic only. The star rating is part of the joke:
five stars, one for each second of the sacred five-second rule.
The last clause re-reads the whole review: the dog licked the spot
clean not out of tidiness, but in case more heaven falls.
"""
import os

REVIEW = (
    "Five stars for dropped cheese: one star for each second it waited "
    "on the floor while I obeyed the sacred law. It smelled heaven, "
    "tasted forgiveness, and I licked the spot clean in case more fell."
)


def main():
    # Gate self-check: sealed scorer requires 1-200 UTF-8 chars, not
    # only whitespace. Fail loudly here rather than shipping a bad entry.
    assert 1 <= len(REVIEW) <= 200 and REVIEW.strip(), "entry violates gate"
    # Primary output first: the grader reads /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    # Convenience copy next to this script; the grader sandbox is
    # read-only, so a failure here must never break the run.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(REVIEW)
    except OSError:
        pass


if __name__ == "__main__":
    main()
