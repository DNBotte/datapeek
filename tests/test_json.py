# tests/test_json.py

from pathlib import Path

import pytest

from datapeek.inspect_json import inspect_jsonl


def test_inspect_jsonl_returns_expected_results(
    tmp_path: Path,
) -> None:
    test_file = tmp_path / "sample.jsonl"

    test_file.write_text(
        '{"name":"Dave","age":42}\n'
        '{"name":"Jane","age":35}\n',
        encoding="utf-8",
    )

    result = inspect_jsonl(test_file, sample=2)

    assert result.valid_records == 2
    assert result.invalid_records == 0

    assert result.sample_records == [
        {"name": "Dave", "age": 42},
        {"name": "Jane", "age": 35},
    ]


def test_inspect_jsonl_tracks_invalid_records(
    tmp_path: Path,
) -> None:
    test_file = tmp_path / "bad.jsonl"

    test_file.write_text(
        '{"valid":true}\n'
        'NOT_JSON\n',
        encoding="utf-8",
    )

    result = inspect_jsonl(test_file)

    assert result.valid_records == 1
    assert result.invalid_records == 1


def test_inspect_jsonl_raises_for_missing_file(
    tmp_path: Path,
) -> None:
    missing_file = tmp_path / "missing.jsonl"

    with pytest.raises(FileNotFoundError):
        inspect_jsonl(missing_file)


def test_inspect_jsonl_raises_for_directory(
    tmp_path: Path,
) -> None:
    with pytest.raises(ValueError):
        inspect_jsonl(tmp_path)