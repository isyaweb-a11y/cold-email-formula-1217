"""Writes the cold email formula to /output/entry.txt.

Built for any product: three subject lines, a two-minute-research opener,
one low-friction ask, and a follow-up that gives the reader an easy no.
"""

import os

FORMULA = """SUBJECT (pick one, keep under 5 words):
1. [FirstName], quick [pain] question
2. Saw [trigger] at [Company]
3. [Result] without [usual cost]

OPENER (2 minutes of research, never fake it):
Hi [FirstName] - saw [specific trigger: new hire / launch / post] at
[Company]. Teams at that stage usually hit [one concrete pain] right
about now. We help [similar companies] fix it by [mechanism, 6 words
max] - [NamedCustomer] cut [metric] by [number]% in [timeframe].

THE ASK (one, small, easy to refuse):
Worth a 15-minute look at how it'd work for [Company]? If the timing's
wrong, reply "later" and I'll check back next quarter - no sequence,
no chasing.

- [YourName], [Role]
P.S. Wrong person? Point me at whoever owns [pain] and I'll bother
them instead.

FOLLOW-UP (day 4, reply in the same thread):
Floating this up once, [FirstName]. If [pain] isn't a priority, a
one-word "no" closes the loop on my end. If it is, here's a 2-minute
loom of [NamedCustomer]'s setup: [link]."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")

if __name__ == "__main__":
    main()
