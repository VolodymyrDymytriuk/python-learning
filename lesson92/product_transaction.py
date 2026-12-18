from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("catalog.db")

product_id = 1
new_price = 120
delete_product_id = 999


def show_state(conn: sqlite3.Connection):
    rows = conn.execute("""
        SELECT id, name, price
        FROM products
        WHERE id IN (1)
        ORDER BY id
    """).fetchall()

    print(rows)


conn = sqlite3.connect(
    DB_PATH,
    autocommit=False
)

try:
    print("До змін:")
    show_state(conn)

    # Перша операція
    new_price = 120
    updated = conn.execute("""
        UPDATE products
        SET price = ?
        WHERE id = ?
    """, (new_price, product_id))
    
    if updated.rowcount != 1:
        raise ValueError("Milk не знайдено")
    print("Після оновлення:")
    show_state(conn)

    # Друга операція
    deleted = conn.execute("""
        DELETE FROM products
        WHERE id = ?
    """, (delete_product_id,))
    
    if deleted.rowcount != 1:
        raise ValueError("Product not found")
    
    print("Після видалення:")
    show_state(conn)

    # Підтвердження обох операцій
    conn.commit()

    print("COMMIT")

except (sqlite3.IntegrityError, ValueError) as error:
    conn.rollback()

    print("ROLLBACK:", error)

except sqlite3.Error:
    conn.rollback()
    raise

finally:
    conn.close()


# Перевірка через нове з'єднання
check_conn = sqlite3.connect(DB_PATH)

try:
    print("Після завершення транзакції:")
    show_state(check_conn)

finally:
    check_conn.close()