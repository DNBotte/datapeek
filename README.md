# datapeek

> Current status: v0.1 development build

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
- What encoding might it use? (planned)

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
- warn about memory-heavy standard JSON parsing
- recommend streaming parsers like `ijson`

### CLI

Examples:

```bash
datapeek size data.csv
datapeek peek data.csv --lines 5
datapeek inspect data.jsonl --sample 10
datapeek line-count giant.csv