"""Run main.py and assert the output is a single line within the gate."""
import subprocess
import sys
from pathlib import Path

from main import LINE, MAX_CHARS


def test_entry():
    subprocess.run([sys.executable, "main.py"], check=True, capture_output=True, text=True)
    primary = Path("/output/entry.txt")
    fallback = Path("output/entry.txt")
    path = primary if primary.exists() else fallback
    raw = path.read_text(encoding="utf-8")
    lines = [ln for ln in raw.splitlines() if ln.strip()]
    assert len(lines) == 1, f"expected exactly one line, got {len(lines)}"
    text = lines[0]
    assert text == LINE
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars exceeds gate 1-{MAX_CHARS}"
    assert len(text.split()) <= 25, "over 25 words"


if __name__ == "__main__":
    test_entry()
    print("test_entry: PASS")
