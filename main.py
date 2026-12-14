"""Write the single-line entry to /output/entry.txt (fallback ./output/entry.txt)."""
from pathlib import Path

LINE = "I'm at 3%, and you're still watching a 47-minute video about why your phone battery dies so fast."
MAX_CHARS = 200


def validate(line: str) -> None:
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    if len(LINE.split()) > 25:
        raise ValueError("line exceeds 25 words")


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
