# Command-line interface for datapeek 

import argparse
from pathlib import Path

from datapeek.size import format_file_size, get_file_size_info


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
