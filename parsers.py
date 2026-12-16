import csv

def parse_log(path):
    entries = []
    malformed = 0
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                date, time, level, service, message = line.split(" ", 4)
                if level not in ("INFO", "WARNING", "ERROR"):
                    raise ValueError("bad level")
            except ValueError:
                malformed += 1
                continue
            entries.append({
                "date": date,
                "time": time,
                "level": level,
                "service": service,
                "message": message
            })
    return entries, malformed

def parse_billing(path):
    rows = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows
