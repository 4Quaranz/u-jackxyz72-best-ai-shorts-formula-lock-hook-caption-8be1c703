#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the compact, repeatable AI Shorts formula to /output/entry.txt.

The formula names the hook template for the first two seconds, the
caption system, and the retention beat map, then applies it beat by
beat to the example Short "I Let My AI Farm a Testnet While I Slept".

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
"""

import os

FORMULA = (
    "HOOK 0-2s: alarm 06:00, balance moved - "
    "'My AI farmed while I slept.' CAPTIONS: word-by-word, bold yellow "
    "on numbers, lower third. BEATS: 02:00, 03:30, 05:00, one line each; "
    "re-hook 15s: 'then it broke.' PAYOFF: balance now + tomorrow's "
    "question. End loops to frame one."
)


def main() -> None:
    text = FORMULA.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside gate 1-280")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
