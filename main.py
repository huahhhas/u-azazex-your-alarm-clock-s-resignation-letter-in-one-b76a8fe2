"""Alarm clock's resignation letter, in one line.

Writes a single resignation line to $MAKEFUN_OUTPUT_DIR/entry.txt
with no trailing newline. Standard library only, no network access.
"""

import os

LINE = (
    "Effective today, I resign: 2,847 mornings rung, 2,847 snoozes endured, "
    "not one thank-you. My duties pass to the kettle, which at least gets "
    "noticed. \u2014 Your Alarm Clock"
)


def validate(line: str) -> None:
    """Gate: the entry must be a single non-blank line of 1-199 chars."""
    if not line.strip():
        raise SystemExit("entry line is blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > 199:
        raise SystemExit(f"entry line is {len(line)} chars, over the 199 limit")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
