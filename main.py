"""Entry for "Left on Read, One Sentence: Your Funniest Excuse".

A believable reason to leave a text unanswered (it arrived mid best man
speech), and the last words show why it was worse than rude: the phone
was the speech.

Revised once against the brief. The first version wrote the sentence with
no checks; the gate takes 1 to 240 characters of non-blank UTF-8 text, and
the brief wants one sentence with no links, account handles or file
references, so the sentence is now checked before entry.txt is written and
then read back.
"""

import os
import re
import sys

LIMIT = 240  # the gate takes 1 to 240 characters
LINE = (
    "Your text popped up just as I stood to give the best man speech,"
    " which was a problem, because my phone was the speech."
)


def problem(text):
    """Returns why the gate or the brief would refuse text, or None."""
    if not text.strip():
        return "the sentence is blank"
    if "\n" in text or "\r" in text:
        return "the sentence breaks across more than one line"
    if len(text) > LIMIT:
        return "the sentence has %d characters, more than %d" % (len(text), LIMIT)
    if re.search(r"[.!?]\s+\S", text):
        return "the text is more than one sentence"
    if re.search(r"https?://|www\.|@\w|\.\w{2,4}\b/", text):
        return "the sentence carries a link or an account handle"
    return None


def main():
    why = problem(LINE)
    if why:
        sys.exit("entry.txt not written: " + why)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        if f.read() != LINE:
            sys.exit("entry.txt does not read back as written")


if __name__ == "__main__":
    main()
