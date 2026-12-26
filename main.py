"""make.fun entry: Not a Fact-Checker.

Writes the one-line excuse to /output/entry.txt as required by the
make.fun Kit submission rules, after validating its format.
"""

import os

ENTRY = 'I woke you at 6:45; you said "I\'m up," so I clocked out—I\'m an alarm clock, not a fact-checker.'


def validate(entry: str = ENTRY) -> None:
    """Validate that the entry is a single, well-formed line."""
    assert entry, "entry must be non-empty"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must be stripped"
    assert 1 <= len(entry) <= 160, "entry must be 1-160 characters"
    assert entry[0].isalpha(), "entry must start with a letter"
    assert entry[-1] in ".!?", "entry must end with . ! or ?"
    for phrase in ("6:45", "I'm up", "clocked out", "fact-checker"):
        assert phrase in entry, f"entry must contain {phrase!r}"


def main() -> None:
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
