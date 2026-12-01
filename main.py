"""The Dinner Table Argument Line — one sharp, funny sentence arguing an
unpopular food opinion.

The line: a burger tastes better upside down. It is a real, defensible
opinion (the thick top bun belongs underneath, soaking up the juice),
specific enough to argue about at any table where burgers are served,
and short enough to land out loud in one breath. The punchline turns the
thin top bun into a hat — a stand-up image, not a flat complaint.
"""

import os

LINE = (
    "A burger tastes better upside down: the thick bun belongs "
    "underneath, soaking up the juice, while the thin one on top is "
    "just a hat."
)


def validate(text: str) -> None:
    """Gate check: 1-180 chars, one line, one sentence, not only whitespace."""
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry must be 1-180 chars, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(LINE)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Re-read and verify what was written is byte-identical to the line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
