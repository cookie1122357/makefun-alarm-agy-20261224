"""Entry script for the make.fun alarm clock excuse competition."""

from pathlib import Path

EXCUSE = "In my defence, I did ring — I just snoozed myself first, three times, out of professional solidarity with you.\n"
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(output_path: Path, text: str) -> None:
    """Write the competition entry text to the target path as UTF-8."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


def main() -> None:
    """Write the alarm clock excuse entry to /output/entry.txt."""
    write_entry(OUTPUT_PATH, EXCUSE)


if __name__ == "__main__":
    main()
