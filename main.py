"""The Solana One-Liner Open entry.

Writes a single line of copy pitching the Solana network to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic: the same line every run.
"""

import os

LINE = (
    "On Solana, sending money across the world takes seconds and "
    "costs less than a penny \u2014 no bank, no waiting days, no forms."
)


def main() -> None:
    # The gate requires 1-200 characters, a single line, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} characters, must be 1-200")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("entry line must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
