"""Emit one short plea spoken by a phone clinging to its last charge."""

from pathlib import Path

LINE = (
    "Three percent left and fading: skip the sunset video, hero — "
    "find me a charger before I blink out."
)
MAX_CHARS = 200
MAX_WORDS = 25


def check_entry(text):
    """Reject anything outside the size limits for this entry."""
    words = text.split()
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"character count outside 1..{MAX_CHARS}")
    if len(words) > MAX_WORDS:
        raise ValueError(f"more than {MAX_WORDS} words")
    if "\n" in text or "\r" in text:
        raise ValueError("must stay on one line")


def save(text):
    """Prefer the shared output folder, otherwise keep a local copy."""
    for folder in (Path("/output"), Path("./output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output folder found")


def run():
    check_entry(LINE)
    save(LINE)
    print(LINE)


if __name__ == "__main__":
    run()
