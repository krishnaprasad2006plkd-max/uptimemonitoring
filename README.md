UptimeWatch – Week 1 DevOps Internship Project

# UptimeWatch – Website Uptime Monitor

## Overview

UptimeWatch is a Python-based website monitoring tool that checks the availability of multiple websites, retrieves HTTP status codes, and measures response times.

## Features

- Checks multiple websites from a configuration file.
- Measures HTTP response time in milliseconds.
- Identifies UP and DOWN websites.
- Handles connection errors and timeouts.
- Returns appropriate process exit codes.

## Technologies Used

- Python
- Requests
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

```bash
python check.py
```

## Exit Codes

- `0` – All websites are UP.
- `1` – At least one website is DOWN.

## Author

Krishnaprasad

## Project

UptimeWatch – Week 2 DevOps Internship Project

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

**Windows PowerShell:**

```powershell
New-Item -ItemType Directory -Force -Path results

docker run --rm -v "${PWD}/results:/app/results" uptimewatch
```

### Configure timeout

```powershell
docker run --rm -e TIMEOUT=2 -v "${PWD}/results:/app/results" uptimewatch
```

### Persistent Results

Monitoring results are stored in:

```text
results/history.json
```

Each execution appends new website monitoring records, including timestamps, HTTP status codes, website status and response times.

### Technologies

- Python
- Requests
- Docker
- JSON
- Git and GitHub