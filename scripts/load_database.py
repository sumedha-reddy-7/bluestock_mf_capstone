
from pathlib import Path
import pandas as pd
import sqlite3

ROOT = Path(__file__).resolve().parents[1]

PROCESSED = ROOT / "data" / "processed"
DB = ROOT / "data" / "db" / "mutual_fund.db"

nav = pd.read_csv(PROCESSED / "clean_nav.csv")
transactions = pd.read_csv(PROCESSED / "clean_transactions.csv")

conn = sqlite3.connect(DB)

nav.to_sql("nav_history", conn, if_exists="replace", index=False)

transactions.to_sql("investor_transactions", conn, if_exists="replace", index=False)

print("Database created successfully!")

print("NAV records:", len(nav))
print("Transaction records:", len(transactions))

conn.close()
