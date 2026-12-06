#!/usr/bin/env python3
"""Out of Office, Out of Patience.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

The line: the assistant answers in the flat voice of a support desk,
confirming the sender's ticket is received, reviewed — and closed, with
the reason doing the damage in the last three words.
"""

import os

REPLY = (
    "Thank you for your email. Your ticket has been received, reviewed, "
    "and closed. Reason: resolved by absence."
)


def main() -> None:
    # The gate allows 1 to 160 characters of UTF-8 text; refuse to write
    # anything outside it rather than submit an invalid entry.
    assert 1 <= len(REPLY.encode("utf-8")) <= 160, "reply outside 1-160 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REPLY)


if __name__ == "__main__":
    main()
