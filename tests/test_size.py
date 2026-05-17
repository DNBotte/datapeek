from pathlib import Path

import pytest

from datapeek.size import get_file_size_info


def test_get_file_size_info_returns_expected_values(tmp_path: Path) -> None:
    test_file = tmp_path / "sample.txt"
    test_file.write_text("hello\nworld\n", encoding="utf-8")

    info = get_file_size_info(test_file)

    assert info.path == test_file
    assert info.bytes == 12
    assert info.kb == pytest.approx(12 / 1024)
    assert info.mb == pytest.approx(12 / 1024 / 1024)
    assert info.gb == pytest.approx(12 / 1024 / 1024 / 1024)
    assert info.pandas_warning is False


def test_get_file_size_info_raises_for_missing_file(tmp_path: Path) -> None:
    missing_file = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        get_file_size_info(missing_file)


def test_get_file_size_info_raises_for_directory(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        get_file_size_info(tmp_path)


def test_pandas_warning_can_trigger_with_low_threshold(tmp_path: Path) -> None:
    test_file = tmp_path / "sample.csv"
    test_file.write_text("a,b,c\n1,2,3\n", encoding="utf-8")

    info = get_file_size_info(test_file, pandas_warning_threshold_mb=0)

    assert info.pandas_warning is True
