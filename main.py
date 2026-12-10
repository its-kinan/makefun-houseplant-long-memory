"""The Houseplant's Long Memory — make.fun entry.

Writes one line, the note a neglected houseplant leaves for the person
who forgot to water it, to /output/entry.txt.

Deterministic: a single constant line, no network, no clock, no random
input. Two runs write byte-identical output.
"""

from pathlib import Path

LINE = "Thank you for remembering me today \u2014 my dry soil and I had almost forgotten what your watering can looks like."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("line outside the 1-200 character gate")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if not LINE.strip():
        raise SystemExit("line must not be only white space")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
