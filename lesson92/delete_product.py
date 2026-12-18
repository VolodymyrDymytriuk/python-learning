from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("catalog.db")

product_id = 4


conn = sqlite3.connect(
    DB_PATH,
    autocommit = False
)

try:
    cursor = conn.execute("""
        DELETE FROM products
        WHERE id = ?
    """, (product_id,))

    if cursor.rowcount == 0:
        conn.rollback()
        print("Product not found")
    else:
        conn.commit()

        print("Product deleted successfully")
        print("Deleted rows:", cursor.rowcount)

    products = conn.execute("""
        SELECT id, name, price
        FROM products
        ORDER BY id
    """).fetchall()

    for product in products:
        print(product)

except sqlite3.Error as error:
    conn.rollback()
    print("Database error:", error)
    raise

finally:
    conn.close()