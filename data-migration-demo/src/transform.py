"""
transform.py
- Reads raw CSV
- Cleans data (removes duplicates, drops invalid rows)
- Sorts by score desc, then created_at asc
- Adds `rank` (1..n) and `passed` column (score >= threshold)
Outputs transformed CSV.
"""
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")
RAW_FILE = DATA_DIR/"raw_data.csv"
OUT_FILE = DATA_DIR/"transformed_data.csv"

def transform(df: pd.DataFrame, pass_threshold: float = 50.0) -> pd.DataFrame:
    # basic cleaning
    df = df.dropna(subset=["id","score","created_at"])
    # coerce types
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df = df.dropna(subset=["score"])
    # remove duplicates by id (keep latest by created_at)
    df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
    df = df.sort_values(["id","created_at"], ascending=[True, False]).drop_duplicates("id", keep="first")
    # sort final view by score desc, created_at asc
    df = df.sort_values(["score", "created_at"], ascending=[False, True]).reset_index(drop=True)
    df["rank"] = df["score"].rank(method="min", ascending=False).astype(int)
    df["passed"] = df["score"] >= pass_threshold
    return df

def run(in_path=RAW_FILE, out_path=OUT_FILE, threshold=50.0):
    df = pd.read_csv(in_path)
    out = transform(df, pass_threshold=threshold)
    out.to_csv(out_path, index=False)
    print(f"Transformed {len(out)} rows -> {out_path}")

if __name__ == "__main__":
    run()
