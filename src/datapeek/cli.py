# cli.py
# /datapeek/src/datapeek/cli.py

# Command-line interface for datapeek 

import argparse
from pathlib import Path

from datapeek.size import format_file_size, get_file_size_info
from datapeek.peek import peek_file
from datapeek.line_count import count_lines
from datapeek.inspect_csv import inspect_csv
from datapeek.filetypes import detect_file_type
from datapeek.inspect_json import inspect_json, inspect_jsonl

def build_parser() -> argparse.ArgumentParser:
    # Build the datapeek CLI parser

    parser = argparse.ArgumentParser(
        prog="datapeek",
        description="Safely inspect large data files before loading them.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    size_parser = subparsers.add_parser(
        "size",
        help="Show file size without loading the file.",
    )
    size_parser.add_argument(
        "path",
        type=Path,
        help="Path to the file.",
    )
    size_parser.add_argument(
        "--pandas-warning-mb",
        type=int,
        default=500,
        help="Warn when file size is at least this many MB. Default: 500.",
    )

    # peek command
    peek_parser = subparsers.add_parser(
        "peek",
        help="Display the first N lines of a file.",
    )

    peek_parser.add_argument(
        "path",
        type=Path,
        help="Path to the file.",
    )

    peek_parser.add_argument(
        "--lines",
        type=int,
        default=5,
        help="Number of lines to display.",
    )

        # line-count command
    line_count_parser = subparsers.add_parser(
        "line-count",
        help="Count lines without loading the full file.",
    )

    line_count_parser.add_argument(
        "path",
        type=Path,
        help="Path to the file.",
    )

    # inspect command
    inspect_parser = subparsers.add_parser(
        "inspect",
        help="Inspect a data file based on file type.",
    )

    inspect_parser.add_argument(
        "path",
        type=Path,
        help="Path to the file.",
    )

    inspect_parser.add_argument(
        "--sample",
        type=int,
        default=5,
        help="Number of sample rows or records.",
    )

    return parser


def main() -> None:
    # Run the datapeek CLI

    parser = build_parser()
    args = parser.parse_args()

    if args.command == "size":
        info = get_file_size_info(
            args.path,
            pandas_warning_threshold_mb=args.pandas_warning_mb,
        )
        print(format_file_size(info))

    elif args.command == "peek":
        lines = peek_file(args.path, lines=args.lines)

        for line in lines:
            print(line)

    elif args.command == "line-count":
        total_lines = count_lines(args.path)

        print(f"Total lines: {total_lines}")

    elif args.command == "inspect":
        file_type = detect_file_type(args.path)

        if file_type == "csv":
            result = inspect_csv(args.path, sample=args.sample)

            print("Type: CSV")
            print(f"Columns: {result.column_count}")
            print("Header:")
            print(",".join(result.header))
            print()
            print("Sample Rows:")

            for row in result.sample_rows:
                print(",".join(row))

        elif file_type == "jsonl":
            result = inspect_jsonl(args.path, sample=args.sample)

            print("Type: JSONL")
            print(f"Valid records: {result.valid_records}")
            print(f"Invalid records: {result.invalid_records}")
            print()
            print("Sample Records:")

            for record in result.sample_records:
                print(record)

        elif file_type == "json":
            result = inspect_json(args.path)

            print("Type: JSON")
            print("Warning:")
            print(result.warning)
            print()
            print("First Chunk:")
            print(result.first_chunk)

        else:
            print(f"Unsupported file type: {file_type}")

       # print(f"Total lines: {total_lines}")