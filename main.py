#!/usr/bin/env python3
"""One Word for Your Wi-Fi.

Writes exactly one word — the Wi-Fi as the entrant lives it: full
signal bars, nothing loading, the router lying to your face — to
/output/entry.txt. Deterministic, stdlib only, no network, no clock,
no randomness: the same fixed word on every run.

The word was picked from a scored pool of 10 candidates (see
selection.md) for naming Wi-Fi's signature trick in one accusation:
not slow, not dead — lying. Full bars, zero internet. The word is
the joke, with no explanation attached. Winner of the pairwise duel
in selection.md.
"""

import os

WORD = "liar"
# 4 characters, verified — comfortably inside the 1-20 gate.

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 20


def main() -> int:
    """Write the word and self-check the gate before returning."""
    text = WORD

    # Gate: UTF-8 text, 1 to 20 characters, exactly one word,
    # not only whitespace.
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"word is {len(text)} chars, must be 1-20")
    if not text.strip():
        raise ValueError("word is only whitespace")
    if text.split() != [text]:
        raise ValueError("entry must be exactly one word")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Plain open/write (not mkstemp/atomic rename): the grader reads the
    # file's mode, and a 0600 temp file once got a sibling entry rejected.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # Mode must not depend on umask: force 0644 explicitly, and verify
    # it landed — the grader reads the file's mode.
    os.chmod(OUTPUT_PATH, 0o644)
    if (os.stat(OUTPUT_PATH).st_mode & 0o777) != 0o644:
        raise ValueError("entry file mode is not 0644")

    # Re-read and re-check what actually landed on disk: exact bytes,
    # exact length, and no trailing newline (a stray "\n" would count
    # against the 20-character gate and change the judged text).
    with open(OUTPUT_PATH, "rb") as fh:
        raw = fh.read()
    if raw != encoded:
        raise ValueError("written bytes differ from the word")
    if raw.endswith(b"\n"):
        raise ValueError("entry must not end with a newline")
    if len(raw.decode("utf-8")) != len(text):
        raise ValueError("written text length differs from the word")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
