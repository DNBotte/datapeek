# tests/test_filetypes.py

from datapeek.filetypes import detect_file_type


def test_detect_file_type_csv() -> None:
    assert detect_file_type("data.csv") == "csv"


def test_detect_file_type_json() -> None:
    assert detect_file_type("data.json") == "json"


def test_detect_file_type_jsonl() -> None:
    assert detect_file_type("data.jsonl") == "jsonl"


def test_detect_file_type_txt() -> None:
    assert detect_file_type("data.txt") == "txt"


def test_detect_file_type_is_case_insensitive() -> None:
    assert detect_file_type("DATA.CSV") == "csv"


def test_detect_file_type_unknown() -> None:
    assert detect_file_type("data.xlsx") == "unknown"