"""Write the meeting doze excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, I was not asleep, I was in a one-on-one with the "
    "quarterly numbers and they finally stopped talking back."
)
LIMIT = 160
OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def validate_line(text, limit):
    """One clean, blurt-able line inside the 160-character gate."""
    assert 1 <= len(text) <= limit, "line outside the character gate"
    assert "\n" not in text, "the excuse must stay on one line"
    assert text.startswith("Sorry"), "wake up apologizing, fast"
    assert "one-on-one" in text, "keep the workplace misdirection"
    return text


def main():
    excuse = validate_line(LINE, LIMIT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")


if __name__ == "__main__":
    main()
