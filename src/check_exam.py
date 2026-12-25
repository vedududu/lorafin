"""Check an exam file: every item is well formed and its gold SQL runs."""
import json
import sqlite3
import sys
from collections import Counter
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "data" / "ledgermind.db"
FIELDS = {"id", "category", "question", "sql"}
CATEGORIES = {"easy", "joins", "grouping", "dates", "tricky", "ranking", "multistep"}

path = Path(sys.argv[1])
with open(path, encoding="utf-8") as f:
    items = json.load(f)

con = sqlite3.connect(f"{DB.as_uri()}?mode=ro", uri=True)
seen_ids = set()
problems = 0

for item in items:
    item_id = item.get("id", "?")
    sql = item.get("sql", "")
    issues = []

    if set(item) != FIELDS:
        issues.append(f"fields are {sorted(item)}")
    if item_id in seen_ids:
        issues.append("duplicate id")
    seen_ids.add(item_id)
    if item.get("category") not in CATEGORIES:
        issues.append(f"unknown category {item.get('category')!r}")
    if "'now'" in sql.lower() or "current_" in sql.lower():
        issues.append("uses today's date, use a fixed date")

    rows = []
    try:
        rows = con.execute(sql).fetchall()
        if not rows:
            issues.append("empty result")
        elif rows == [(0,)] or rows == [(None,)]:
            issues.append(f"answer is just {rows[0][0]}")
    except sqlite3.Error as e:
        issues.append(f"SQL error: {e}")

    if issues:
        problems += 1
        print(f"{item_id}  PROBLEM  {'; '.join(issues)}")
    else:
        print(f"{item_id}  ok  {len(rows)} rows, first: {rows[0]}")

con.close()

print()
print(f"{len(items)} items, {problems} with problems")
print("per category:", dict(Counter(item.get("category") for item in items)))