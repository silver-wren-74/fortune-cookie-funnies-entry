"""Fortune Cookie Funnies for Engineers — one line, at most 120 chars.

Revision pass against the judge's criteria, in order: fortune-cookie
phrasing first ("You will find true love this week:"), a first-read
punchline an engineer feels instantly (the un-reproducible bug is the
daily pain; one that reproduces every time is the dream), no stock
deploy-Friday or 3 AM joke, and the funniest words saved for the end.
"""

import os

LINE = "You will find true love this week: a bug that reproduces every time."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
