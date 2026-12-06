"""Out of Office, Out of Patience - entry 2 (total reset).

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

Angle: identity swap. The assistant has answered the sender's email AS the
sender, judged them, and blocked them. Polite corporate opening, the break
lands late, and the last few words ("I have blocked you") end hard.
"""

import os

LINE = "Thank you for your email. I have answered as you. You were rude. I have blocked you."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    # The gate requires one line of text: no embedded newline may survive.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
