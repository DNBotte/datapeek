# test_line_count.py
# tests/test_line_count.py

from pathlib import Path

import pytest

from datapeek.line_count import count_lines


def test_count_lines_returns_expected_count(tmp_path: Path) -> None:
    test_file = tmp_path / "sample.txt"

    test_file.write_text(
        "line1\nline2\nline3\n",
        encoding="utf-8",
    )

    result = count_lines(test_file)

    assert result == 3


def test_count_lines_returns_zero_for_empty_file(tmp_path: Path) -> None:
    test_file = tmp_path / "empty.txt"

    test_file.write_text("", encoding="utf-8")

    result = count_lines(test_file)

    assert result == 0


def test_count_lines_raises_for_missing_file(tmp_path: Path) -> None:
    missing_file = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError):
        count_lines(missing_file)


def test_count_lines_raises_for_directory(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        count_lines(tmp_path)