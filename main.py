#!/usr/bin/env python3
"""Entry for u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.

Writes one line, the funniest excuse for skipping a meeting, to
/output/entry.txt. The program is fully deterministic: it writes the
same pinned bytes on every run, verifies them against the pinned
SHA-256 and byte count before printing anything, and exits non-zero
if the check fails.

Gate (from the kit's competition.yaml): /output/entry.txt must be
UTF-8 text of 1 to 140 characters, not only white space. This entry
is 85 characters (87 bytes UTF-8) including the trailing newline.
"""

import hashlib
import os
import sys

LINE = "Sorry \u2014 I'm stuck in the lift with the CEO, so technically I'm already in a meeting."

EXPECTED_TEXT = LINE + "\n"
EXPECTED_BYTES = 87
EXPECTED_SHA256 = "b243cd8fc006ad4e50b23c2c454465c98d26c75f5f2b31829f584ffb18a77ef3"


def main() -> int:
    text = EXPECTED_TEXT
    data = text.encode("utf-8")

    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 140) or not text.strip():
        print("gate check failed: entry must be 1-140 non-blank characters",
              file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: bytes on disk differ from pinned bytes",
              file=sys.stderr)
        return 1

    print(f"wrote {out_path}: {len(text)} chars, {len(data)} bytes, "
          f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
