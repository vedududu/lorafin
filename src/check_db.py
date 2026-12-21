"""Check that data/ledgermind.db is the right database."""
import hashlib
import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "data" / "ledgermind.db"

with open(DB, "rb") as f:
    fingerprint = hashlib.file_digest(f, "sha256").hexdigest()
print("SHA-256:", fingerprint)

con = sqlite3.connect(f"{DB.as_uri()}?mode=ro", uri=True)
tables = con.execute(
    "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
).fetchall()
print(f"{len(tables)} tables")
for (name,) in tables:
    count = con.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
    print(f"  {name:<16} {count:>10,}")
con.close()