"""Standup alibi sprint entry.

Writes a single-sentence excuse for missing the morning standup into
``entry.txt`` inside the output directory the harness points at.
"""

import os

ALIBI_LINE = "Sorry I missed standup, my cat walked across my keyboard, approved my own pull request, and then unplugged the router to celebrate."


def alibi_is_valid(text):
    """Check *text* against the competition gate.

    The gate wants UTF-8 text of 1 to 180 characters, a single line,
    and more than just whitespace.
    """
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if text != text.strip():
        return False
    if len(text) < 1 or len(text) > 180:
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def pick_output_dir():
    """Resolve the harness output directory from the environment."""
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    if not alibi_is_valid(ALIBI_LINE):
        raise SystemExit("alibi fails the entry gate")
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ALIBI_LINE)


if __name__ == "__main__":
    main()
