# src/datapeek/__init__.py

# datapeek: safely inspect large data files before loading them

from datapeek.filetypes import detect_file_type
from datapeek.inspect_csv import CsvInspection, inspect_csv
from datapeek.inspect_json import JsonInspection, JsonlInspection, inspect_json, inspect_jsonl
from datapeek.line_count import count_lines
from datapeek.peek import peek_file
from datapeek.size import FileSizeInfo, get_file_size_info

__version__ = "0.1.0"

__all__ = [
    "CsvInspection",
    "FileSizeInfo",
    "JsonInspection",
    "JsonlInspection",
    "count_lines",
    "detect_file_type",
    "get_file_size_info",
    "inspect_csv",
    "inspect_json",
    "inspect_jsonl",
    "peek_file",
]