"""One-line alarm clock review, written as a blurb for the snooze button."""

import os

REVIEW = (
    "Five stars: it has woken me, my neighbors, and a houseplant I thought "
    "was dead, and snooze just schedules the sequel."
)
LIMIT = 140  # the blurb cap from the brief; the clock respects nothing else


def deliver(text):
    assert 0 < len(text) <= LIMIT, len(text)
    assert "\n" not in text
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    deliver(REVIEW)
