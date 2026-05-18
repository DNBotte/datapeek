# src/datapeek/inspect_csv.py

# CSV inspection utilities

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CsvInspection:
    # Basic CSV inspection results

    path: Path
    header: list[str]
    column_count: int
    sample_rows: list[list[str]]


def inspect_csv(
    file_path: str | Path,
    sample: int = 5,
    encoding: str = "utf-8",
) -> CsvInspection:
     # Inspect a CSV file without loading it fully 

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    with path.open("r", encoding=encoding, newline="") as file:
        reader = csv.reader(file)

        try:
            header = next(reader)
        except StopIteration:
            header = []

        sample_rows = []

        for _ in range(sample):
            try:
                row = next(reader)
            except StopIteration:
                break

            sample_rows.append(row)

    return CsvInspection(
        path=path,
        header=header,
        column_count=len(header),
        sample_rows=sample_rows,
    )