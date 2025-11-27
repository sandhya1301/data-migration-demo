"""
generate_data.py
Creates a sample CSV (simulating data collection).
"""
import csv
import random
import uuid
from datetime import datetime, timedelta
from pathlib import Path

OUT = Path("data")
OUT.mkdir(exist_ok=True)

def generate_rows(n=200):
    base = datetime.utcnow()
    for i in range(n):
        created = base - timedelta(minutes=random.randint(0, 60*24*30))
        yield {
            "id": str(uuid.uuid4()),
            "name": random.choice(["Alice","Bob","Charlie","Diana","Eve","Frank"]),
            "score": round(random.uniform(10, 100), 2),
            "created_at": created.isoformat()
        }

def write_csv(path=OUT/"raw_data.csv", n=200):
    rows = list(generate_rows(n))
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id","name","score","created_at"])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print(f"Wrote {len(rows)} rows to {path}")

if __name__ == "__main__":
    write_csv()
