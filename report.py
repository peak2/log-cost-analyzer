import json
import csv
from collections import Counter, defaultdict

def build_reports(entries, billing_rows):
    # Log counts: ERROR and WARNING per service
    log_counts = {}
    for e in entries:
        svc = e["service"]
        if svc not in log_counts:
            log_counts[svc] = {"ERROR": 0, "WARNING": 0}
        if e["level"] in ("ERROR", "WARNING"):
            log_counts[svc][e["level"]] += 1

    # Billing totals per team
    billing = {}
    for r in billing_rows:
        team = r["team"]
        if team not in billing:
            billing[team] = {"total_cost": 0.0, "total_budget": 0.0}
        billing[team]["total_cost"] += float(r["cost"])
        billing[team]["total_budget"] += float(r["budget"])
    for team in billing:
        billing[team]["over_budget"] = billing[team]["total_cost"] > billing[team]["total_budget"]

    # Stretch goal: busiest minute
    minute_counts = Counter(f"{e['date']} {e['time'][:5]}" for e in entries)
    busiest_minute, busiest_count = minute_counts.most_common(1)[0] if minute_counts else ("", 0)

    return log_counts, billing, busiest_minute, busiest_count

def write_json(path, log_counts, billing, malformed, busiest_minute, busiest_count):
    data = {
        "malformed_lines_skipped": malformed,
        "busiest_minute": {"minute": busiest_minute, "count": busiest_count},
        "log_by_service": log_counts,
        "billing_by_team": billing
    }
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def write_csv(path, log_counts, billing):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["type", "name", "col1", "col2", "col3"])
        for svc, c in sorted(log_counts.items()):
            w.writerow(["log", svc, c["ERROR"], c["WARNING"], ""])
        for team, b in sorted(billing.items()):
            w.writerow(["billing", team, f"{b['total_cost']:.2f}", f"{b['total_budget']:.2f}", "Yes" if b["over_budget"] else "No"])
