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

UptimeWatch – Week 1 DevOps Internship Project
