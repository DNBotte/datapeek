# tests/test_peek.py

from pathlib import Path

import pytest

from datapeek.peek import peek_file


def test_peek_file_returns_requested_lines(tmp_path: Path) -> None:
    test_file = tmp_path / "sample.txt"

    test_file.write_text(
        "line1\nline2\nline3\nline4\n",
        encoding="utf-8",
    )

    result = peek_file(test_file, lines=2)

    assert result == ["line1", "line2"]


def test_peek_file_returns_all_lines_if_file_is_short(tmp_path: Path) -> None:
    test_file = tmp_path / "short.txt"

    test_file.write_text(
        "only-one-line\n",
        encoding="utf-8",
    )

    result = peek_file(test_file, lines=5)

    assert result == ["only-one-line"]


def test_peek_file_raises_for_missing_file(tmp_path: Path) -> None:
    missing_file = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError):
        peek_file(missing_file)


def test_peek_file_raises_for_directory(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        peek_file(tmp_path)