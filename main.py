"""Next week's wallet horoscope, in one sentence.

Mercury is moving into the wallet and leaving with the last stablecoin,
and both the dip and the pump are traps. This script keeps the forecast
in a constant, runs it past a small table of checks, and writes it out.
"""

import os
import sys
from pathlib import Path


FORECAST = "Mercury enters your wallet next week and pockets your last stablecoin. The dip is a trap; so is the pump."

CHECKS = [
    ("not blank", lambda line: line.strip() != ""),
    ("no leading or trailing space", lambda line: line == line.strip()),
    ("two sentences, no more", lambda line: line.count(".") == 2),
    ("mentions the wallet", lambda line: "wallet" in line),
    ("at most 140 characters", lambda line: len(line) <= 140),
    ("at most 20 words", lambda line: len(line.split()) <= 20),
]


def run_checks(line):
    failures = [label for label, test in CHECKS if not test(line)]
    if failures:
        raise SystemExit("horoscope failed its checks: " + "; ".join(failures))


def store(line):
    run_checks(line)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


if __name__ == "__main__":
    saved_at = store(FORECAST)
    sys.stdout.write(f"horoscope ({len(FORECAST.split())} words) written to {saved_at}\n")
