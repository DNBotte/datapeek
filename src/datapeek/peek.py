# src/datapeek/peek.py

"""Utilities for peeking at file contents safely."""

from pathlib import Path


def peek_file(
    file_path: str | Path,
    lines: int = 5,
    encoding: str = "utf-8",
) -> list[str]:
    """Return the first N lines from a file."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    output = []

    with path.open("r", encoding=encoding) as file:
        for _ in range(lines):
            line = file.readline()

            if not line:
                break

            output.append(line.rstrip("\n"))

    return output