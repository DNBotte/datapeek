# datapeek

Safely inspect large data files before loading them into pandas or other memory-heavy tools.

---

## Purpose

`datapeek` is a lightweight Python package and CLI utility for safely inspecting potentially massive data files before accidentally flooding RAM.

The goal is to answer questions like:

- How large is this file?
- Is this safe to load into pandas?
- What does the structure look like?
- Is this CSV malformed?
- Is this JSONL valid?
- How many lines are in this thing?
- What encoding might it use?

Without loading the full file into memory.

---

## Real-World Motivation

Some datasets are deceptively huge.

Examples:
- giant CSV exports
- JSON dumps
- trading position archives
- clickstream logs
- telemetry data
- badly compressed vendor extracts
- “temporary” files from someone who retired 6 years ago

Loading a 27GB JSON directly into pandas is how laptops become space heaters.

`datapeek` is intended as a defensive data engineering tool.

---

## Learning Goals

This project is intentionally designed to practice:

- Python package development
- src/ project layout
- module organization
- CLI development
- argparse
- pytest
- editable installs
- virtual environments
- dependency management
- git workflow
- defensive data engineering habits

---

## Design Principles

- Avoid loading full files into memory
- Prefer streaming/lazy operations
- Minimize dependencies
- Keep architecture modular
- Make CLI and Python API both usable
- Build incrementally
- Stay practical over academic

---

# Planned Features

## v0.1

### File Size Inspection

- get raw file size
- display bytes / KB / MB / GB
- pandas safety warning threshold

### File Peeking

- safely read first N lines
- avoid full-file loading

### Lazy Line Counting

- count lines incrementally
- support giant text files

### File Type Detection

Supported:
- csv
- json
- jsonl
- txt

Planned later:
- parquet
- feather
- avro
- gzip support

### CSV Inspection

Without pandas:
- detect header
- count columns
- sample rows
- delimiter awareness later

### JSONL Inspection

- stream line-by-line
- validate sampled JSON
- avoid full parse

### Standard JSON Inspection

- inspect only initial chunk
- warn about giant JSON objects
- recommend streaming parsers like `ijson`

### CLI

Examples:

```bash
datapeek size data.csv
datapeek peek data.csv --lines 5
datapeek inspect data.jsonl --sample 10
datapeek line-count giant.csv
```

### Python API

Example:

```python
from datapeek.size import get_file_size_info

info = get_file_size_info("huge.csv")

print(info.mb)
```

---

# Planned Project Structure

```text
datapeek/
├── .venv/
├── pyproject.toml
├── README.md
├── .gitignore
├── src/
│   └── datapeek/
│       ├── __init__.py
│       ├── cli.py
│       ├── core.py
│       ├── size.py
│       ├── peek.py
│       ├── inspect_csv.py
│       ├── inspect_json.py
│       ├── warnings.py
│       ├── utils.py
│       └── filetypes.py
└── tests/
    ├── test_size.py
    ├── test_peek.py
    ├── test_csv.py
    ├── test_json.py
    └── test_filetypes.py
```

---

# Initial CLI Commands

## File Size

```bash
datapeek size path/to/file.csv
```

Example output:

```text
Path: sample.csv
Bytes: 1,234,567
KB: 1,205.63
MB: 1.18
GB: 0.0011
```

---

## Peek File

```bash
datapeek peek path/to/file.csv --lines 5
```

Example output:

```text
name,age,city
Dave,42,Philly
Jane,35,Boston
...
```

---

## Line Count

```bash
datapeek line-count path/to/file.csv
```

Example output:

```text
Total lines: 58234921
```

---

## Inspect CSV

```bash
datapeek inspect path/to/file.csv
```

Example output:

```text
Type: CSV
Columns: 12
Header:
id,name,amount,date

Sample Rows:
1,Dave,100.50,2026-01-01
2,Jane,87.12,2026-01-02
```

---

## Inspect JSONL

```bash
datapeek inspect path/to/file.jsonl --sample 3
```

Example output:

```text
Valid JSON lines: 3/3

Sample Records:
{"id":1,"name":"Dave"}
{"id":2,"name":"Jane"}
```

---

# Development Environment

Current target environment:

- Windows 11
- WSL
- Python 3.11+
- VS Code
- pytest
- editable installs

---

# Dependency Philosophy

v0.1 uses:
- standard library only

Potential future additions:
- ijson
- rich
- pyarrow
- chardet or charset-normalizer

Only if genuinely useful.

---

# Installation (Planned)

## Create Virtual Environment

Run inside the project root:

```bash
python3 -m venv .venv
```

Activate:

```bash
source .venv/bin/activate
```

Install package in editable mode:

```bash
pip install -e ".[dev]"
```

---

# Testing

Run tests:

```bash
pytest
```

---

# Future Ideas

Potential future features:

- parquet metadata inspection
- gzip streaming
- schema inference
- column profiling
- null-rate estimates
- approximate memory estimation
- encoding detection
- delimiter detection
- recursive directory scanning
- Spark-friendly helpers
- DuckDB integration
- safe sampling for giant datasets

---

# Philosophy

Measure twice.
Load once.

Prefer cautious inspection over accidental RAM arson.