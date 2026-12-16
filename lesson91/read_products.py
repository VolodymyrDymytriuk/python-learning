from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("catalog.db")


min_price = 100
max_price = 150
limit = 2
skip = 0


conn = sqlite3.connect(DB_PATH)

try:
    count_row = conn.execute(
        "SELECT COUNT(*) FROM products"
    ).fetchone()
    filtered_count = conn.execute("""
        SELECT COUNT(*)
        FROM products
        WHERE price >= ? AND price <= ?
    """, (min_price, max_price)).fetchone()

    total = filtered_count[0]

    print("Товарів після фільтрації:", total)
    print("Усього продуктів в таблиці:", count_row[0])

    rows = conn.execute("""
        SELECT id, name, price
        FROM products
        WHERE price >= ? AND price <= ?
        ORDER BY id
        LIMIT ? OFFSET ?
    """, (min_price, max_price, limit, skip)).fetchall()
    
    has_next = skip + len(rows) < total

    print("Товарів на сторінці:", len(rows))
    print("Наступна сторінка:", has_next)
    
    for product in rows:
        print(product)

finally:
    conn.close()