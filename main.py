"""Mom Just Learned to Text: one line, written to /output/entry.txt.

The joke is a literal misreading: Mom gets an automated verification
code, thanks the sender like a person, declines the code because she
already has a spare key, and then tells a stranger where it is hidden.
All caps because she has not found caps lock yet; signed like a letter.
"""

from pathlib import Path

# One text message, at most 120 characters (the gate's cap).
LINE = (
    "THANK YOU FOR CODE 482913, DEAR. I DON'T NEED IT, "
    "THE SPARE KEY IS UNDER THE BLUE POT. COME ANYTIME. LOVE, MOM"
)

MAX_CHARS = 120
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> str:
    """Write the one-liner to the grader's output file and return it."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, cap is {MAX_CHARS}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(write_entry())
