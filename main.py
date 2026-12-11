"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest "Restart Required to Install Updates"
popup line to /output/entry.txt.

The joke is the operating system itself, in first person, announcing
the restart that will close your 40 unsaved tabs — then shrugging off
the damage with a casual "I already forgot what was in them." The
popup doesn't apologise; it confesses it never cared. Familiar dread,
an unexpected turn, and a cold punchline in one breath.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The gate requires 1 to 199 characters.
MAX_ENTRY_LENGTH = 199

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs will be "
    "closed \u2014 don't worry, I already forgot what was in them."
)


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) < 1 or len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the "
            f"{MAX_ENTRY_LENGTH} character limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Gate requires the entry to be a single line of 1-199 characters;
    # write it with a trailing newline so the file ends cleanly.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
