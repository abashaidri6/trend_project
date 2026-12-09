import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "project.db"

if not DB_PATH.exists():
    print("ERROR: project.db not found!")
else:
    print("Database found:", DB_PATH)

    con = sqlite3.connect(DB_PATH)

    tables = [
        "posts",
        "topics",
        "reps",
        "daily",
        "emerging",
        "forecasts",
        "metrics"
    ]

    for table in tables:
        count = con.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        print(f"{table}: {count:,} rows")

    con.close()
    print("\nDatabase verification completed!")