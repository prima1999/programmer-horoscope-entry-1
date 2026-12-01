"""One-line programmer horoscope for the make.fun bounty.

The program writes one horoscope line to /output/entry.txt.
That line is the whole entry: a Jupiter-ruled sprint forecast for a
programmer whose story-point estimates are about to betray them.
"""

from pathlib import Path

HOROSCOPE = "Jupiter blesses your sprint: every estimate you gave will be wrong by exactly one Fibonacci number, and nobody will notice until Friday's demo."

OUTPUT_PATH = "/output/entry.txt"


def main():
    output = Path(OUTPUT_PATH)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(HOROSCOPE, encoding="utf-8")


if __name__ == "__main__":
    main()
