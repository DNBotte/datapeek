# line_count.py
# src/datapeek/line_count.py

# Utilities for counting lines safely

from pathlib import Path


def count_lines(
    file_path: str | Path,
    encoding: str = "utf-8",
) -> int:
    # Count lines in a file without loading the full file

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    line_count = 0

    with path.open("r", encoding=encoding) as file:
        for _ in file:
            line_count += 1

    return line_count