# Server Report

A Python server inventory and monitoring tool that reads server information from JSON, generates fleet health statistics, identifies missing ownership tags, and flags servers with high CPU utilization.

## Features
- Loads server inventory from JSON.
- Counts running and stopped servers.
- Identifies servers missing owner tags.
- Flags servers with CPU utilization of 80% or higher.
- Exports high-CPU servers to CSV.

## Project Structure

```text
server-report/
├── inventory.py
├── servers.json
├── report.csv
└── README.md
```

## Requirements
- Python 3

No external dependencies required.

## Usage

Run:

```bash
python3 inventory.py
```

## Expected Results

- Total servers: 7
- Running: 5
- Stopped: 2
- Missing owner tags: web-03, cache-01
- High CPU servers: web-01, cache-01

The application generates `report.csv`.

## Technologies
- Python
- JSON
- CSV
- File Handling
- Functions
