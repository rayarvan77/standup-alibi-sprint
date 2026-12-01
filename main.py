"""Standup Alibi Sprint entry.

Writes one original one-line excuse for missing the morning standup
to /output/entry.txt. The excuse: the neighbour's parrot learned the
standup link and has been joining since 8 a.m. — and its status updates
are clearer than the human's.
"""

import os

LINE = (
    "My neighbour's parrot learned my standup link and has been joining "
    "since 8 a.m., and honestly its status updates are clearer than mine."
)

MAX_CHARS = 180


def validate(text):
    """Enforce every gate in the brief; raise ValueError on failure.

    Gates: non-empty text, 1-180 chars, exactly one line, one sentence,
    no leading or trailing whitespace, no control characters, no double
    spaces, and a closing sentence mark so the excuse reads as one
    finished sentence.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with a sentence mark")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    return True


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
