[![UptimeWatch Tests](https://github.com/krishnaprasad2006plkd-max/uptimemonitoring/actions/workflows/test.yml/badge.svg)](https://github.com/krishnaprasad2006plkd-max/uptimemonitoring/actions/workflows/test.yml)

# UptimeWatch – Website Uptime Monitor

## Overview

UptimeWatch is a Python-based website monitoring tool that checks the availability of multiple websites, retrieves HTTP status codes, and measures response times.

The project was developed as part of a DevOps internship, progressing from a Python-based monitoring script to a Dockerized application with persistent monitoring history.

## Features

- Checks multiple websites from a configuration file.
- Measures HTTP response time in milliseconds.
- Identifies UP and DOWN websites.
- Handles connection errors and timeouts.
- Supports configurable timeout values through environment variables.
- Saves monitoring results in JSON format.
- Maintains persistent monitoring history.
- Runs inside a Docker container.

## Technologies Used

- Python
- Requests
- Docker
- JSON
- Git
- GitHub

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd uptimewatch
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Add website URLs to `sites.txt`, one URL per line.

## Usage

Run the monitoring script:

```bash
python check.py
```

## Docker Deployment

### Build the Docker image

```bash
docker build -t uptimewatch .
```

### Run the container

```bash
docker run --rm uptimewatch
```

### Run with persistent storage

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path results

docker run --rm -v "${PWD}/results:/app/results" uptimewatch
```

### Configure timeout

```powershell
docker run --rm -e TIMEOUT=2 -v "${PWD}/results:/app/results" uptimewatch
```

## Persistent Results

Monitoring results are stored in:

```text
results/history.json
```

Each execution appends new website monitoring records, including:

- Timestamp
- Website URL
- Website status
- HTTP status code
- Response time in milliseconds

The results directory is mounted as a Docker volume so monitoring history remains available on the host machine even after the container stops.

## Exit Codes

- `0` – All websites are UP.
- `1` – At least one website is DOWN.

## Project Progress

### Week 1 – Python Website Uptime Monitor

- Developed the Python monitoring script.
- Implemented website availability checks.
- Measured response times.
- Handled connection errors and timeouts.
- Used Git and GitHub for version control.

### Week 2 – Dockerization and Persistent Storage

- Created a Dockerfile.
- Built a Docker image.
- Configured environment variables.
- Implemented JSON-based monitoring history.
- Used Docker volume mounting for persistent storage.

## Author

Krishnaprasad
