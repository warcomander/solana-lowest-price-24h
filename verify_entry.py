"""Local verification for the Solana lowest-price entry.

Runs main.py twice into different output dirs and checks the grader gate:
- both runs byte-identical (determinism)
- entry.txt decodes as UTF-8, 1..180 chars, not whitespace-only

Prints PASS with the numbers each round; exits non-zero on any failure.
"""

import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = HERE / "main.py"


def run_once(out_dir: Path) -> bytes:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(out_dir))
    proc = subprocess.run(
        [sys.executable, str(MAIN)],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    if proc.returncode != 0:
        raise SystemExit(f"main.py failed: {proc.stdout}{proc.stderr}")
    target = out_dir / "entry.txt"
    if not target.is_file():
        raise SystemExit("main.py did not write entry.txt")
    return target.read_bytes()


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        first = run_once(Path(tmp) / "run1")
        second = run_once(Path(tmp) / "run2")
    h1 = hashlib.sha256(first).hexdigest()
    h2 = hashlib.sha256(second).hexdigest()
    if h1 != h2:
        raise SystemExit(f"NON-DETERMINISTIC: {h1} != {h2}")
    text = first.decode("utf-8")
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"gate length fail: {len(text)} chars")
    if not text.strip():
        raise SystemExit("gate fail: whitespace only")
    print(f"PASS determinism sha256 {h1}")
    print(f"PASS gate {len(text)} chars, {len(first)} bytes")
    print(f"entry: {text!r}")


if __name__ == "__main__":
    main()
