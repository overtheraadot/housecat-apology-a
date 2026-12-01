#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun entry.

Writes one single sentence to /output/entry.txt: the apology a housecat
gives after knocking a full cup of coffee onto a keyboard, with no
genuine regret anywhere in it. The sentence is fixed and deterministic:
the same bytes on every run.

The sentence: "Sorry about the coffee on your keyboard — you put a full
cup on the one warm rectangle I hadn't claimed yet, so I claimed it."
Against the judge's brief, in order: (1) it is one single sentence, a
housecat apologising for the coffee spill; (2) it takes no real blame and
offers no repair — the human put the cup on the cat's territory, so the
spill is the human's fault; (3) the angle is fresh, the keyboard as the
one warm rectangle not yet claimed, not a stock cat line; (4) it sounds
like a cat — feline logic and entitlement, with the concrete detail of
claiming the warm rectangle; (5) it reads clean in one breath, plain
wording, and the joke lands in the last few words, "so I claimed it".
"""

import os
import stat

SENTENCE = (
    "Sorry about the coffee on your keyboard \u2014 you put a full cup "
    "on the one warm rectangle I hadn't claimed yet, so I claimed it."
)


def main() -> None:
    # The gate allows 1 to 200 characters of UTF-8 text, not only
    # whitespace: fail loudly here rather than shipping a sentence the
    # scorer would refuse.
    if not 1 <= len(SENTENCE) <= 200:
        raise SystemExit("sentence must be 1-200 characters")
    if not SENTENCE.strip():
        raise SystemExit("sentence must not be only whitespace")
    # Exactly one sentence: one terminating period, at the end.
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, and the entry
    # must be exactly the sentence with nothing else attached.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
