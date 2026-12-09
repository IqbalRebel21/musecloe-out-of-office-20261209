#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single out-of-office auto-reply line to /output/entry.txt.

The line was picked for the judge's brief, in order: it is a line a
real person would set as an auto-reply; it is warm on first read
(grandmother); it finds the laugh without meanness; and it carries a
specific voice. The craft, per the humour notes: setup (grandma is
answering my inbox) + punch (she asked my boss "who is this?") +
escalation beat (twice) that lands on the speaker, with the funniest
word last.
"""

import os

# Setup + punch + escalation, one sentence, no wasted words.
# Revision: dropped "has" — "already asked" is tighter, same beat.
LINE = (
    "Out of office: my grandmother is answering my inbox "
    "and already asked my boss 'who is this?' twice."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
