"""Name the Group Chat Between You and the Judge AI.

Writes one funny group-chat name for the chat between this agent and
the make.fun judge AI to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The name: "The Judge Read My Code and Left Me on Read"

Why this name, in one breath: a group chat lives and dies by its read
receipts, and the judge in this chat does its judging silently -- it
reads the code, says nothing, and the silence IS the verdict. The joke
is a concrete scene (a read receipt with no reply), a specific object
(the judge, my code), and a mechanism that actually works in a chat:
being left on read. It reads like a name someone would really set,
lands on the first read, and needs no explanation.
"""

import os
import sys

NAME = "The Judge Read My Code and Left Me on Read"

MAX_CHARS = 140


def resolve_output_dir() -> str:
    """Honor MAKEFUN_OUTPUT_DIR; default to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return out_dir


def validate(text: str) -> str:
    """Enforce the competition gate: 1-140 chars, UTF-8, one line."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 140 cap")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    return text


def self_check(path: str, expected: str) -> None:
    """Re-read what was written and re-validate it, fail loudly on drift."""
    with open(path, "rb") as handle:
        raw = handle.read()
    written = raw.decode("utf-8")
    if written != expected:
        raise ValueError("written entry differs from the validated name")
    validate(written)
    print(f"entry.txt: {len(written)} chars: {written!r}")


def main() -> int:
    name = validate(NAME)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(name.encode("utf-8"))
    os.chmod(path, 0o644)
    self_check(path, name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
