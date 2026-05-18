# src/datapeek/inspect_json.py

# JSON and JSONL inspection utilities

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class JsonlInspection:
    # Basic JSONL inspection results

    path: Path
    valid_records: int
    invalid_records: int
    sample_records: list[dict]


def inspect_jsonl(
    file_path: str | Path,
    sample: int = 5,
    encoding: str = "utf-8",
) -> JsonlInspection:
    # Inspect JSONL safely line-by-line

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    valid_records = 0
    invalid_records = 0
    sample_records = []

    with path.open("r", encoding=encoding) as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            try:
                record = json.loads(line)

                valid_records += 1

                if len(sample_records) < sample:
                    sample_records.append(record)

            except json.JSONDecodeError:
                invalid_records += 1

    return JsonlInspection(
        path=path,
        valid_records=valid_records,
        invalid_records=invalid_records,
        sample_records=sample_records,
    )


@dataclass(frozen=True)
class JsonInspection:
    # Basic standard JSON inspection results

    path: Path
    first_chunk: str
    warning: str


def inspect_json(
    file_path: str | Path,
    chunk_size: int = 1000,
    encoding: str = "utf-8",
) -> JsonInspection:
    # Inspect only the first chunk of a standard JSON file

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    with path.open("r", encoding=encoding) as file:
        first_chunk = file.read(chunk_size)

    warning = (
        "Large standard JSON files may require a streaming parser "
        "such as ijson."
    )

    return JsonInspection(
        path=path,
        first_chunk=first_chunk,
        warning=warning,
    )