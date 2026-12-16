from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("catalog.db")


min_year = 2020
limit = 2
skip = 1


conn = sqlite3.connect(DB_PATH)

try:
    count_row = conn.execute(
        "SELECT COUNT(*) FROM cars"
    ).fetchone()

    print("Усього авто в таблиці:", count_row[0])

    rows = conn.execute("""
        SELECT id, brand, year, price
        FROM cars
        WHERE year >= ?
        ORDER BY id
        LIMIT ? OFFSET ?
    """, (min_year, limit, skip)).fetchall()

    for car in rows:
        print(car)

finally:
    conn.close()