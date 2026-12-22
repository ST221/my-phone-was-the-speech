"""Entry for the "Left on Read" one-sentence excuse contest on make.fun.

A parent is honestly answering a text when a toddler reports on the fish. The sentence
stops at the child's last word and leaves the reader to do the arithmetic.

Revised once against the brief: the first version wrote the sentence unchecked. The contest
wants one sentence of at most 240 characters, clear about the unsent reply, with no link or
handle, so that is tested before entry.txt is written, and the file is read back.
"""

import os
import re
import sys

MOST = 240
LINE = (
    "I was halfway through replying when my three-year-old walked in"
    ' and said, "The fish is all dry now."'
)


def objections(line):
    """Yield whatever in the line the contest would object to."""
    if not line.strip() or len(line) > MOST:
        yield f"{len(line)} characters, where 1 to {MOST} are allowed"
    if len(re.findall(r"[.!?]", line)) != 1 or "\n" in line:
        yield "not exactly one sentence"
    if "replying" not in line:
        yield "nothing about the missing reply"
    if re.search(r"[@#/]|www", line):
        yield "something like a link or a handle"


def main():
    why = list(objections(LINE))
    if why:
        sys.exit("entry.txt not written: " + "; ".join(why))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as out:
        out.write(LINE.encode("utf-8"))
    with open(path, "rb") as back:
        if back.read().decode("utf-8") != LINE:
            sys.exit("entry.txt does not read back as written")


if __name__ == "__main__":
    main()
