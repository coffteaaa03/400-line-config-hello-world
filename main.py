"""Entry for the make.fun bounty: Funniest One-Line Excuse.

Writes one line -- an AI agent's excuse for adding a 400-line config
file just to print hello world -- to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "I wrote a 400-line config file to print hello world so Legal could "
    "approve each letter, Ops could rate-limit the space, and our intern "
    "could spend Friday finding the greeting."
)


def check_gate(text: str) -> None:
    """Fail fast if the entry would miss the sealed gate.

    The gate accepts UTF-8 text of 1 to 300 characters, not only
    whitespace; the task itself wants exactly one line.
    """
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-300")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_gate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
