# Ts-Academy python
import json
import csv
import sys


def load_servers(filepath="servers.json"):
    try:
        with open(filepath, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: {filepath} not found.")
        sys.exit(1)


def count_statuses(servers):
    running = 0
    stopped = 0

    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1

    return running, stopped


def find_missing_owners(servers):
    missing = []

    for server in servers:
        if "owner" not in server["tags"]:
            missing.append(server["name"])

    return missing


def flag_high_cpu(servers):
    high_cpu = []

    for server in servers:
        if server["cpu"] >= 80:
            high_cpu.append(server)

    return high_cpu


def save_report(servers, filepath="report.csv"):
    fieldnames = ["name", "env", "status", "cpu"]

    with open(filepath, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for server in servers:
            writer.writerow({
                "name": server["name"],
                "env": server["env"],
                "status": server["status"],
                "cpu": server["cpu"]
            })

    print(f"Report saved to {filepath}")


def main():
    servers = load_servers()

    running, stopped = count_statuses(servers)
    missing = find_missing_owners(servers)
    high_cpu = flag_high_cpu(servers)

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {', '.join(missing)}")
    print(f"High CPU (80%+): {', '.join(s['name'] for s in high_cpu)}")

    save_report(high_cpu)


if __name__ == "__main__":
    main()
