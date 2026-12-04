"""The Easiest Bounty in the World — one word.

The word: defenestration — the act of throwing someone (or something)
out of a window. It lands in one breath, is funny, strange, and powerful
all at once, and needs no explanation to hit. A single word that conjures
a whole scene: the shove, the glass, the fall. No other word in the
English language packs a story, a joke, and a crime into fourteen
letters.

The program writes exactly that one word — nothing else, no trailing
newline — to /output/entry.txt as UTF-8 text.
"""

from pathlib import Path

WORD = "defenestration"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
