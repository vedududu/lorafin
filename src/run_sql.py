"""Run one SQL query on the bank database (read-only) and print the result."""
import sqlite3
import sys
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "data" / "ledgermind.db"
MAX_ROWS_SHOWN = 20

sql = sys.argv[1]

con = sqlite3.connect(f"{DB.as_uri()}?mode=ro", uri=True)
cursor = con.execute(sql)
columns = [d[0] for d in cursor.description]
rows = cursor.fetchall()
con.close()

print(" | ".join(columns))
for row in rows[:MAX_ROWS_SHOWN]:
    print(" | ".join(str(value) for value in row))
print(f"({len(rows)} rows)")