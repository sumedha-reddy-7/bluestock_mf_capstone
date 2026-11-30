import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "db" / "mutual_fund.db"

conn = sqlite3.connect(DB)
cursor = conn.cursor()

tables = ["nav_history", "investor_transactions"]

for table in tables:
    print("\nTable:", table)
    cursor.execute(f"PRAGMA table_info({table})")

    columns = cursor.fetchall()

    for column in columns:
        print(column[1])

conn.close()