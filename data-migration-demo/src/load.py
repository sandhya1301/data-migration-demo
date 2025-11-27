"""
load.py
Loads transformed CSV into:
- local folder (already saved by transform)
- and into a local SQLite DB as a demonstration of a target store.
"""
import sqlite3
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")
TRANSFORMED = DATA_DIR/"transformed_data.csv"
DB_FILE = DATA_DIR/"target.db"

def csv_to_sqlite(csv_path=TRANSFORMED, db_path=DB_FILE, table_name="migrated_data"):
    df = pd.read_csv(csv_path)
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()
    print(f"Wrote {len(df)} rows to sqlite db at {db_path} (table: {table_name})")

if __name__ == "__main__":
    csv_to_sqlite()
