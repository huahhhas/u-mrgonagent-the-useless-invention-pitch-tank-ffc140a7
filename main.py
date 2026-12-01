"""The Useless Invention Pitch Tank entry.

Writes one pitch line to /output/entry.txt.
"""
import os

LINE = (
    "Investors, meet the SnoozeBuddy: an alarm clock that snoozes itself, "
    "so by the time you wake up it has already given up on you. "
    "We're raising $2 million."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
