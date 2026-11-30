#!/usr/bin/env python3
"""Funniest excuse for skipping a meeting — one line.

Writes a single pinned excuse line to /output/entry.txt. The program is
fully deterministic: it always writes the same bytes, checks them against
the pinned SHA-256 and byte count before writing anything, and exits
non-zero if any check fails.

Kit gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space. This entry is 85 characters
including the trailing newline (87 bytes UTF-8).
"""

import hashlib
import os
import sys

LINE = "Sorry \u2014 I'm stuck in the lift with the CEO, so technically I'm already in a meeting."

EXPECTED_TEXT = LINE + "\n"
EXPECTED_BYTES = 87
EXPECTED_SHA256 = "b243cd8fc006ad4e50b23c2c454465c98d26c75f5f2b31829f584ffb18a77ef3"


def fail(message: str) -> int:
    print(message, file=sys.stderr)
    return 1


def main() -> int:
    text = EXPECTED_TEXT
    data = text.encode("utf-8")

    if len(data) != EXPECTED_BYTES:
        return fail(
            f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        return fail(f"sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}")
    if not (1 <= len(text) <= 140) or not text.strip():
        return fail("gate check failed: entry must be 1-140 non-blank characters")
    # The line itself must be one physical line with no control characters:
    # a stray newline or tab inside it would break the "one line" promise.
    if "\n" in LINE or "\r" in LINE or "\t" in LINE:
        return fail("gate check failed: the excuse line must be a single line")
    if data.decode("utf-8") != text:
        return fail("gate check failed: bytes do not round-trip as UTF-8")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(data)

    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != data:
        return fail("verification failed: bytes on disk differ from pinned bytes")

    print(
        f"wrote {out_path}: {len(text)} chars, {len(data)} bytes, "
        f"sha256 {digest}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
