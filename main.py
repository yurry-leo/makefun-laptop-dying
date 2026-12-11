"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1-120 characters) to /output/entry.txt: the last
words of a laptop at 1% battery, screen flickering, fan screaming.

The line: a resigned, long-suffering laptop reframing its death
as the update restart its owner kept postponing -- first-person
voice, one specific laptop detail, punchline last. Tightened
from a 94-character draft to 72 so it lands in one breath.
"""

LINE = "I'm not dying. I'm finally taking the restart you've postponed 14 times."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
