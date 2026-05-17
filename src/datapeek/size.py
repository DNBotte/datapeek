"""File size utilities for datapeek."""

from dataclasses import dataclass
from pathlib import Path


Bytes_per_KB = 1024
Bytes_per_MB = Bytes_per_KB * 1024
Bytes_per_GB = Bytes_per_MB * 1024

Defaul_Pandas_Warning_Threshold_MB = 500


@dataclass(frozen=True)
class FileSizeInfo:
    # Basic file size metadata

    path: Path
    bytes: int
    kb: float
    mb: float
    gb: float
    pandas_warning: bool


def get_file_size_info(
    file_path: str | Path,
    pandas_warning_threshold_mb: int = Defaul_Pandas_Warning_Threshold_MB,
) -> FileSizeInfo:
    # Return file size info without loading the file into memory

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    size_bytes = path.stat().st_size
    size_kb = size_bytes / Bytes_per_KB
    size_mb = size_bytes / Bytes_per_MB
    size_gb = size_bytes / Bytes_per_GB

    return FileSizeInfo(
        path=path,
        bytes=size_bytes,
        kb=size_kb,
        mb=size_mb,
        gb=size_gb,
        pandas_warning=size_mb >= pandas_warning_threshold_mb,
    )


def format_file_size(info: FileSizeInfo) -> str:
    # Format file size info for CLI output

    lines = [
        f"Path: {info.path}",
        f"Bytes: {info.bytes:,}",
        f"KB: {info.kb:,.2f}",
        f"MB: {info.mb:,.2f}",
        f"GB: {info.gb:,.4f}",
    ]

    if info.pandas_warning:
        lines.append(
            "WARNING: File may be unsafe to load directly into pandas."
        )

    return "\n".join(lines)
