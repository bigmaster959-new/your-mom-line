"""Your Mom's Most Repeated Line — make.fun entry.

Writes one original line to /output/entry.txt: the sentence Mom has
said ten thousand times, every single morning at the front door, on
the way out to school — the jacket lecture, with the history behind
it baked into one sentence.

The program validates its own output against the competition gate
before finishing: the file must be UTF-8 text of 1 to 200 characters,
a single line, and not only white space.
"""

import os
import sys

LINE = (
    "Put your jacket on before you leave \u2014 I'm not driving to "
    "school again because you 'forgot' it was winter."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly instead of writing bad output."""
    if not text.strip():
        raise ValueError("line must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def verify_written(expected: str) -> None:
    """Independent byte-level check of what landed on disk.

    Reads the raw bytes back, decodes them strictly as UTF-8, and
    confirms the exact bytes, the character count, and that no control
    character or trailing newline crept in — a second gate pass that
    does not trust the first write path.
    """
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    if raw != expected.encode("utf-8"):
        raise ValueError("written bytes do not match the expected UTF-8 bytes")
    if raw.endswith(b"\n") or raw.endswith(b"\r"):
        raise ValueError("output must not end with a newline")
    if any(b < 0x20 and b not in (0x09,) for b in raw):
        raise ValueError("output contains a control character")
    decoded = raw.decode("utf-8")  # strict; raises on bad UTF-8
    validate(decoded)


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Re-read what was written and re-check it, so a bad write cannot slip through.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written output does not match the line")
    validate(written)
    verify_written(LINE)
    print(f"wrote {OUTPUT_PATH}: {len(written)} chars, gate OK")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
