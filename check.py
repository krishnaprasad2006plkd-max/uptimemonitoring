
import requests
import time
import sys
import os
import json

from pathlib import Path
from datetime import datetime, timezone


# Configuration from environment variables

def get_timeout():

    timeout_value = os.getenv("TIMEOUT", "5")

    try:
        timeout = float(timeout_value)

        if timeout <= 0:
            raise ValueError

        return timeout

    except ValueError:
        print("Error: TIMEOUT must be a positive number.")
        sys.exit(1)


TIMEOUT = get_timeout()

SITES_FILE = Path(os.getenv("SITES_FILE", "sites.txt"))

RESULTS_FILE = Path(
    os.getenv("RESULTS_FILE", "results/history.json")
)


# Read websites from configuration file

def read_sites():

    try:
        with open(SITES_FILE, "r") as file:
            return [
                line.strip()
                for line in file
                if line.strip()
            ]

    except OSError as error:
        print(f"Error reading sites file: {error}")
        return None


# Check individual website

def check_website(url):

    try:
        start_time = time.perf_counter()

        headers = {
            "User-Agent": "UptimeWatch/1.0"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=TIMEOUT
        )

        end_time = time.perf_counter()

        response_time = round(
            (end_time - start_time) * 1000, 2
        )

        status_code = response.status_code

        status = "DOWN" if status_code >= 400 else "UP"

        return status, status_code, response_time

    except requests.exceptions.RequestException as error:

        print(f"Request failed for {url}: {error}")

        return "DOWN", None, None


# Load existing history

def load_history():

    if not RESULTS_FILE.exists():
        return []

    try:
        with open(RESULTS_FILE, "r") as file:
            history = json.load(file)

        if not isinstance(history, list):
            raise ValueError("History must be a JSON list")

        return history

    except (json.JSONDecodeError, ValueError):

        print("Warning: Results file is corrupted.")
        print("Creating a fresh history file.")

        backup = RESULTS_FILE.with_name(
            RESULTS_FILE.stem + ".corrupt" + RESULTS_FILE.suffix
        )

        counter = 1

        while backup.exists():
            backup = RESULTS_FILE.with_name(
                f"{RESULTS_FILE.stem}.corrupt{counter}"
                f"{RESULTS_FILE.suffix}"
            )
            counter += 1

        RESULTS_FILE.rename(backup)

        return []


# Save monitoring results

def save_history(new_results):

    RESULTS_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    history = load_history()

    history.extend(new_results)

    with open(RESULTS_FILE, "w") as file:
        json.dump(history, file, indent=4)


# Main application

def main():

    sites = read_sites()

    if sites is None:
        sys.exit(1)

    results = []
    down_count = 0

    checked_at = datetime.now().astimezone().isoformat(
        timespec="seconds"
    )

    print("\n========== UPTIMEWATCH ==========\n")

    print(
        f"{'Website':<35} {'Status':<10} "
        f"{'HTTP':<10} {'Response Time'}"
    )

    print("-" * 75)

    for site in sites:

        status, code, response_time = check_website(site)

        if status == "DOWN":
            down_count += 1

        time_display = (
            f"{response_time} ms"
            if response_time is not None
            else "N/A"
        )

        print(
            f"{site:<35} {status:<10} "
            f"{str(code or 'ERROR'):<10} {time_display}"
        )

        results.append({
            "checked_at": checked_at,
            "site": site,
            "status": status,
            "status_code": code,
            "response_time_ms": response_time
        })

    save_history(results)

    print("\n-----------------------------------")
    print(f"Total websites: {len(sites)}")
    print(f"UP: {len(sites) - down_count}")
    print(f"DOWN: {down_count}")

    print(f"\nHistory saved to: {RESULTS_FILE}")

    if down_count > 0:
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()
