import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DB = ROOT / "data" / "db" / "mutual_fund.db"
SQL_FILE = ROOT / "sql" / "01_basic_checks.sql"

conn = sqlite3.connect(DB)
cursor = conn.cursor()

with open(SQL_FILE, "r") as file:
    queries = file.read().split(";")

for query in queries:
    if query.strip():
        cursor.execute(query)
        print(cursor.fetchall())

conn.close()