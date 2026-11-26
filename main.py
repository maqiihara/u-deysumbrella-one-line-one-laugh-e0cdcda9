"""One Line, One Laugh — make.fun entry.

Writes a single funny line to /output/entry.txt.
"""

import os

ENTRY = "I asked my GPS for the scenic route and it took me past my ex's house twice \u2014 even the satellites are petty."


def validate(text):
    """Mirror the sealed gate: UTF-8 text of 1-140 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if not 1 <= len(text) <= 140:
        return False
    text.encode("utf-8")
    return True


def main():
    if not validate(ENTRY):
        raise SystemExit("entry fails the 1-140 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
