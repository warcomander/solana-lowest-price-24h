"""Solana lowest-price call for make.fun.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

The program is fully deterministic: the call is fixed at build time from
the market read of 8 Dec 2026 and needs no network, no input data and no
randomness at run time. Market read (8 Dec 2026 ~21:40 WIB): SOL ~$59.84,
down ~2% in 24h and ~18% on the week, with daily lows of $58.94 (7 Dec),
$56.49 (6 Dec) and $53.02 (5 Dec) — a downtrend that has not found a
floor yet. The call breaks the most recent swing low ($56.49, 6 Dec) by a
hair: bold enough for a trader to act on, anchored to a real level.
"""

import os
from pathlib import Path

# The call: one exact number, one concrete level, no range, no hedge.
ENTRY = "SOL bottoms at $56.40 in the next 24h - the 18% weekly slide breaks the Dec 6 low of $56.49."

MAX_CHARS = 180


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry length {len(text)} outside 1..{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("entry is whitespace only")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
