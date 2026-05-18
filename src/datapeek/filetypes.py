# src/datapeek/filetypes.py

# Utilities for detecting file types from file paths

from pathlib import Path


SUPPORTED_FILE_TYPES = {
    ".csv": "csv",
    ".json": "json",
    ".jsonl": "jsonl",
    ".txt": "txt",
}


def detect_file_type(file_path: str | Path) -> str:
    # Detect file type from a file path suffix

    path = Path(file_path)
    suffix = path.suffix.lower()

    return SUPPORTED_FILE_TYPES.get(suffix, "unknown")