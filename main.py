#!/usr/bin/env python3
"""Write one wallet Yelp review to /output/entry.txt.

The review is a fixed, hand-written line, so every run produces the
same bytes and the entry can be graded twice with identical results.
"""

import os
import sys

REVIEW = (
    "★★☆☆☆ I'm funding his $11.99/mo meditation app (opened once, "
    "March) and the $64 air fryer he bought at 1:47am 'to save money' "
    "— I keep the receipts, he keeps the delusion; would be emptied again."
)

MAX_CHARS = 199


def output_path(argv):
    """Return where the entry goes.

    The grader runs with no arguments and expects /output/entry.txt.
    A path argument (or MAKEFUN_OUTPUT_DIR) only overrides that so the
    program can be tried locally without touching /output.
    """
    if len(argv) > 1:
        return argv[1]
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                        "entry.txt")


def validate(review):
    """Check the review against the bounty gate before writing."""
    assert 1 <= len(review) <= MAX_CHARS, "review outside 1-199 char gate"
    assert review.strip() == review and review, "review has stray whitespace"
    assert "\n" not in review, "review must be a single line"
    # Yelp voice: a five-glyph star rating up front (two stars earned,
    # three withheld), spoken by the wallet about its owner's spending.
    rating = review.split(" ", 1)[0]
    assert rating == "★★☆☆☆" and len(rating) == 5, \
        "review must open with a two-star rating"
    assert "I'm funding" in review, "wallet must speak in first person"
    assert "$11.99/mo" in review and "meditation app" in review, \
        "review must name the forgotten subscription"
    assert "$64 air fryer" in review and "1:47am" in review, \
        "review must name the impulse buy and its hour"
    assert review.endswith("would be emptied again."), \
        "review must land its fond final turn"


def main(argv):
    validate(REVIEW)

    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (REVIEW + "\n").encode("utf-8")
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), \
        "file must end with exactly one newline"
    with open(path, "wb") as handle:
        handle.write(data)

    # Read it back: the file must hold exactly the review and one newline.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.decode("utf-8").rstrip("\n") == REVIEW
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
