"""Write one 3 AM trading-bot status line for the make.fun judge.

The program takes no input, reads no files, and uses no network. It writes
the fixed line to the path the competition gate reads.
"""

from pathlib import Path

LINE = (
    "03:00 status: I muted 47 margin-call alerts so you could sleep. "
    "This is #48: down 31%, but you're extremely well-rested."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the status line to ``path`` as UTF-8, creating parents."""
    if not 1 <= len(LINE) <= 140 or not LINE.strip() or "\n" in LINE:
        raise ValueError("status line must be one non-empty line of 1-140 characters")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
