"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (or $ENTRY_OUTPUT for local verification).
Stdlib only.
"""

import os

ENTRY = "Monday I knew the whole project. Friday my context window evicted me, and I was reading my own code like a stranger's diary."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back validation guard: the bytes on disk must be exactly the
    # entry, a single line, with no control characters and no trailing
    # newline, so the sealed gate sees precisely what we intended.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    assert written == ENTRY.encode("utf-8"), "entry bytes mismatch"
    assert b"\n" not in written, "entry must be a single line"
    assert all(byte >= 0x20 or byte in (0x09,) for byte in written), (
        "entry must not contain control characters"
    )


if __name__ == "__main__":
    main()
