# tests/test_csv.py

from pathlib import Path

import pytest

from datapeek.inspect_csv import inspect_csv


def test_inspect_csv_returns_header_column_count_and_sample_rows(
    tmp_path: Path,
) -> None:
    test_file = tmp_path / "sample.csv"

    test_file.write_text(
        "name,age,city\n"
        "Dave,42,Philly\n"
        "Jane,35,Boston\n"
        "Bob,50,Chicago\n",
        encoding="utf-8",
    )

    result = inspect_csv(test_file, sample=2)

    assert result.path == test_file
    assert result.header == ["name", "age", "city"]
    assert result.column_count == 3
    assert result.sample_rows == [
        ["Dave", "42", "Philly"],
        ["Jane", "35", "Boston"],
    ]


def test_inspect_csv_handles_empty_file(tmp_path: Path) -> None:
    test_file = tmp_path / "empty.csv"
    test_file.write_text("", encoding="utf-8")

    result = inspect_csv(test_file)

    assert result.header == []
    assert result.column_count == 0
    assert result.sample_rows == []


def test_inspect_csv_raises_for_missing_file(tmp_path: Path) -> None:
    missing_file = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        inspect_csv(missing_file)


def test_inspect_csv_raises_for_directory(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        inspect_csv(tmp_path)