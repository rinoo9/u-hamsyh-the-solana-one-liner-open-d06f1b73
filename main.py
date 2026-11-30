"""The Solana One-Liner Open — a make.fun entry.

Writes one line of copy pitching Solana to someone who has never
used the network, to /output/entry.txt.

The line is about the network itself: what it does, who it is for,
what it enables. It pitches no coin, no price, no return.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Return the one-line pitch for Solana."""
    return (
        "On Solana, sending money across the world costs less than a text "
        "and lands before your coffee cools — no bank in the middle."
    )


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the line to the output file as UTF-8 text."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main() -> None:
    write_entry(build_line())


if __name__ == "__main__":
    main()
