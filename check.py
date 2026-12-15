import requests
import time
import sys

def read_sites():
    with open("sites.txt","r") as file:
        sites = [line.strip() for line in file if line.strip()]

    return sites

def check_website(url):

    try:
        start_time = time.perf_counter()
        
        headers = {
    "User-Agent": "UptimeWatch/1.0 (Python Website Monitor)"
}
        response = response = requests.get(
    url,
    headers=headers,
    timeout=5
    )

        end_time = time.perf_counter()
        response_time=(end_time - start_time) * 1000
        status_code = response.status_code

        if status_code>=400:
            status = "DOWN"
        else:
            status = "UP"

        return status, status_code, response_time

    except requests.exceptions.RequestException:
        return "DOWN", "ERROR", None

def main():

    sites = read_sites()

    print("\n========== UPTIMEWATCH ==========\n")

    print(f"{'Website':<35} {'Status':<10} {'HTTP':<10} {'Time'}")
    print("-" * 75)

    down_count = 0

    for site in sites:

        status, code, response_time = check_website(site)

        if status == "DOWN":
            down_count += 1

        if response_time is not None:
            time_display = f"{response_time:.2f} ms"
        else:
            time_display = "N/A"

        print(f"{site:<35} {status:<10} {str(code):<10} {time_display}")

    print("\n-----------------------------------")
    print(f"Total websites: {len(sites)}")
    print(f"UP: {len(sites) - down_count}")
    print(f"DOWN: {down_count}")

    if down_count > 0:
        sys.exit(1)
    else:
        sys.exit(0)

if __name__ == "__main__":
    main()