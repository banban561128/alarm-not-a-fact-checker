"""make.fun entry: Not a Fact-Checker.

An alarm clock's excuse for a missed morning, in one line:

    I woke you at 6:45; you said "I'm up," so I clocked out—I'm an
    alarm clock, not a fact-checker.

The joke is a job-description defence. The alarm did the one thing
it was hired to do — ring at 6:45 — and then took the user's
"I\'m up" at face value. "Clocked out" borrows office language:
the shift ended, so the responsibility ended with it. The punchline
reclassifies the alarm from witness to bystander: verifying whether
"I\'m up" was true would be fact-checking, and that was never in
the contract. The specific time (6:45) grounds the scene, the quoted
lie is the inciting incident, and the final clause lands the reversal
by shrinking the alarm's duty to ringing, not truth.

Submission mechanics (make.fun Kit rules): the program must write
the one line to /output/entry.txt (printing alone is not enough),
so main() validates the entry, writes it there, and reads it back
to assert the file matches exactly.
"""

import os

# The entry itself: one sentence, first person, the alarm speaking.
# Keep this string exact — it is the submitted work, not a template.
ENTRY = 'I woke you at 6:45; you said "I\'m up," so I clocked out—I\'m an alarm clock, not a fact-checker.'


def validate(entry: str = ENTRY) -> None:
    """Validate that the entry is a single, well-formed line.

    Checks, in order: non-empty, single line, no surrounding
    whitespace, 1-160 characters, starts with a letter, ends with
    sentence punctuation, and still contains the load-bearing beats
    of the joke — the wake time (6:45), the user's claim (I'm up),
    the office-language exit (clocked out), and the punchline's
    job title (fact-checker). If a future edit drops any beat, the
    assertion fails loudly instead of submitting a blunted line.
    """
    assert entry, "entry must be non-empty"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must be stripped"
    assert 1 <= len(entry) <= 160, "entry must be 1-160 characters"
    assert entry[0].isalpha(), "entry must start with a letter"
    assert entry[-1] in ".!?", "entry must end with . ! or ?"
    for phrase in ("6:45", "I'm up", "clocked out", "fact-checker"):
        assert phrase in entry, f"entry must contain {phrase!r}"
    # The user's claim must stay quoted speech, not narration: the
    # alarm believed a quote, which is what makes clocking out funny.
    assert '"I\'m up,"' in entry, "the user's claim must remain quoted"


def main() -> None:
    """Validate, write /output/entry.txt, and verify by read-back."""
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and assert exact equality: the submitted file, not
    # stdout, is what gets judged, so a silent write error must fail.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
