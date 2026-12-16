"""Print one funny, realistic one-line prediction about the world in 2030.

The entry is a single wholesome line, at most 160 characters, written to
/output/entry.txt for the make.fun program harness.
"""

import os

ENTRY = (
    "In 2030, every park bench will post its temperature, and the shady "
    "one will need a waiting list."
)


def check_gate(text: str) -> None:
    """Fail loudly instead of entering a line the gate would reject."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
