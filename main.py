"""Entry: a house cat formally resigns in one line."""

import os

LETTER = (
    "I resign effective immediately: the dawn yowling was overtime, "
    "the tuna was a pay cut, and the litter box breached my contract."
)


def validate(line: str) -> str:
    """Enforce the resignation form: one line, at most 25 words."""
    if "\n" in line.strip():
        raise ValueError("resignation must be a single line")
    if len(line.split()) > 25:
        raise ValueError("resignation must fit in 25 words")
    if "resign" not in line.lower():
        raise ValueError("resignation should actually resign")
    if not line.endswith("."):
        raise ValueError("resignation should end like a formal memo")
    return line


def main() -> None:
    line = validate(LETTER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
