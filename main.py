"""One sentence for "Left on Read": why the text got no answer.

The sender used a friend's death to get a day off, and that friend is the one who is texting.
The joke needs its order: first the missing reply, then the boss, the day off, and only as the
very last word the reason that was given for it.

The first version wrote the sentence and trusted it. This one refuses to write a sentence that
the contest would turn away or that has lost its order, and reads the file back afterwards.
"""

import os

EXCUSE = (
    "I couldn't text you back in front of my boss "
    "because he gave me Friday off for your funeral."
)
ORDER = ("text you back", "my boss", "Friday off", "funeral.")


def check(line):
    """Raise ValueError if line is not a sentence this contest can take."""
    if not 1 <= len(line) <= 240:
        raise ValueError("the contest takes 1 to 240 characters")
    if sum(line.count(mark) for mark in ".!?\n") != 1:
        raise ValueError("it has to be one sentence on one line")
    if any(sign in line for sign in ("@", "#", "://", "www.")):
        raise ValueError("no links and no handles")
    places = [line.find(words) for words in ORDER]
    if -1 in places or places != sorted(places) or not line.endswith(ORDER[-1]):
        raise ValueError("the funeral has to come last")


def write(line, folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(line)
    with open(path, encoding="utf-8", newline="") as back:
        if back.read() != line:
            raise OSError("entry.txt differs from the sentence")


if __name__ == "__main__":
    check(EXCUSE)
    write(EXCUSE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
