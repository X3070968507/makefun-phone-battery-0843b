"""Write the single-line entry to /output/entry.txt (fallback ./output/entry.txt)."""
from pathlib import Path

LINE = "I'm at 3%, gasping, and you're watching a 47-minute video titled 'Why Your Battery Dies So Fast.'"
MAX_CHARS = 200
MAX_WORDS = 25


def validate(line: str) -> None:
    """Enforce the brief gate: one line, 1-200 chars, at most 25 words."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"line exceeds {MAX_WORDS} words, got {len(line.split())}")


def main() -> None:
    validate(LINE)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
