from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("catalog.db")

product_id = 999
new_name = "Organic Milk"
new_price = 110


conn = sqlite3.connect(
    DB_PATH,
    autocommit=False
)

try:
    cursor = conn.execute("""
    UPDATE products
    SET name = ?,
        price = ?
    WHERE id = ?
""", (
    new_name,
    new_price,
    product_id
))

    print("rowcount =", cursor.rowcount)

    if cursor.rowcount == 0:
        conn.rollback()
        print("Product not found")

    else:
        conn.commit()

        print("Product updated successfully")

        product = conn.execute("""
            SELECT id, name, price
            FROM products
            WHERE id = ?
        """, (product_id,)).fetchone()

        print(product)
    
except sqlite3.Error:
    conn.rollback()
    raise
finally:
    conn.close()