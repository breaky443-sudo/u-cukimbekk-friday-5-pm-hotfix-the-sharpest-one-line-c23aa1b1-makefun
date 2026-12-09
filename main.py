"""Friday 5 PM Hotfix entry: a git commit message for a Friday 5pm hotfix.

Gate: entry.txt must be 1-100 chars, no exclamation marks.
"""

import os

TEXT = "hotfix: deploy reverted, checkout back, weekend saved"

MAX_CHARS = 100


def _check(text):
    assert 1 <= len(text) <= MAX_CHARS, "entry over char gate"
    assert "!" not in text, "no exclamation marks"


def write_entry(text, out_dir):
    """Write one entry text; the grader reads it as another user."""
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)
    return out


def main():
    _check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    print(write_entry(TEXT, out_dir))


if __name__ == "__main__":
    main()
