import sys
import os
from tabulate import tabulate
from parsers import parse_log, parse_billing
from report import build_reports, write_json, write_csv

def main():
    if len(sys.argv) != 3:
        print("Usage: python3 main.py app.log billing.csv")
        sys.exit(1)

    log_path = sys.argv[1]
    billing_path = sys.argv[2]

    if not os.path.exists(log_path):
        print(f"Error: file not found: {log_path}")
        sys.exit(1)
    if not os.path.exists(billing_path):
        print(f"Error: file not found: {billing_path}")
        sys.exit(1)

    entries, malformed = parse_log(log_path)
    billing_rows = parse_billing(billing_path)

    log_counts, billing, busiest_minute, busiest_count = build_reports(entries, billing_rows)

    # Table 1: Logs
    log_table = [[svc, c["ERROR"], c["WARNING"]] for svc, c in sorted(log_counts.items())]
    print("Log counts by service:")
    print(tabulate(log_table, headers=["Service", "ERROR", "WARNING"], tablefmt="grid"))
    print()

    # Table 2: Billing
    bill_table = [[t, f"{b['total_cost']:.2f}", f"{b['total_budget']:.2f}", "Yes" if b["over_budget"] else "No"] for t, b in sorted(billing.items())]
    print("Billing by team:")
    print(tabulate(bill_table, headers=["Team", "Total cost", "Total budget", "Over budget?"], tablefmt="grid"))
    print()
    print(f"Malformed log lines skipped: {malformed}")
    print(f"Busiest minute: {busiest_minute} ({busiest_count} entries)")

    write_json("report.json", log_counts, billing, malformed, busiest_minute, busiest_count)
    write_csv("report.csv", log_counts, billing)
    print("Wrote report.json and report.csv")

if __name__ == "__main__":
    main()
