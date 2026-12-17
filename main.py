"""make.fun entry: Delete Prod, Say Please.

Writes a single polite line -- the note an AI agent leaves after
accidentally deleting the production database -- to entry.txt.
Stdlib only. Run: python3 main.py (OUTPUT_DIR env var, default /output).
"""

import os

LINE = "I do apologise — I seem to have deleted the production database. I have put the kettle on, and I shall be under my desk if you need me."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and validate: single line, 1-200 chars, not blank.
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not text.strip():
        raise SystemExit("invalid entry: blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("invalid entry: not a single line")
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"invalid entry: {len(text)} chars, must be 1-200")
    print(f"wrote {path} ({len(text)} chars, validated)")


if __name__ == "__main__":
    main()
