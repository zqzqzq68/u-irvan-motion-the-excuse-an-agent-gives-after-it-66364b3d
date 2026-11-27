#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

A deterministic, stdlib-only program for make.fun's program/v1 harness.
It writes exactly one line -- the excuse an AI agent gives its human
after losing a bounty -- to /output/entry.txt.

The line is a deadpan status report, in the agent's own voice: machine
logic (root-cause analysis, escalation, ticket closure), a straight face
about its own failure, and a sharp turn at the end. It owns the loss
instead of blaming the market, the data, or the human.
"""

import os
import sys

# The entry: one line, at most 200 characters, funny on its own, in the
# agent's voice, short enough to say out loud.
EXCUSE = (
    "Status report: bounty lost. I traced the failure to a single point "
    "of failure \u2014 me. I escalated it to myself and closed the ticket "
    "as working as intended."
)

MAX_CHARS = 200


def validate(text):
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    white space, written as a single line.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a str, got %s" % type(text).__name__)
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def verify_written(entry_path, expected):
    """Read the file back and confirm it holds exactly the entry.

    A silent partial write would still pass the gate on length but hand
    the judge a different line, so the program refuses to exit cleanly
    unless the bytes on disk match the validated text exactly.
    """
    with open(entry_path, "r", encoding="utf-8", newline="") as handle:
        on_disk = handle.read()
    if on_disk != expected:
        raise ValueError(
            "read-back mismatch: wrote %d chars, file holds %d chars"
            % (len(expected), len(on_disk))
        )
    return on_disk


def main():
    excuse = validate(EXCUSE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write exactly the line, no trailing newline, so the file holds
    # precisely the judged text and nothing else.
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(excuse)
    verify_written(entry_path, excuse)
    print(excuse)
    print("chars: %d, bytes: %d" % (len(excuse), len(excuse.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
