"""Write a one-line review of the writer's own life in 2026 to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Two stars: my free trial of being a morning person expired in "
    "February, but 2026 charged me for the full year anyway."
)


def output_dir() -> Path:
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", Path(__file__).resolve().parent))
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    candidate = Path(raw)
    if candidate.is_absolute():
        return candidate
    return bot_dir / candidate


def validate(line: str) -> None:
    encoded = line.encode("utf-8")
    encoded.decode("utf-8")
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if not line.strip():
        raise ValueError("line must not be whitespace only")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing spaces")
    for char in line:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("line must not contain control characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be a single sentence ending in a period")


def main() -> None:
    validate(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(LINE + chr(10), encoding="utf-8")


if __name__ == "__main__":
    main()
