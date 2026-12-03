"""Wallet Horoscopes for Next Week — one line, at most 20 words."""

import os

ENTRY = "Mercury enters your wallet next week and pockets your last stablecoin. The dip is a trap; so is the pump."
LIMIT = 140


def run():
    text = ENTRY.strip()
    assert text and len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    assert len(text.split()) <= 20, "entry must be 20 words or fewer, got %d" % len(text.split())
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
