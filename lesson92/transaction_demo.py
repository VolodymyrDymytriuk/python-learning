from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("catalog.db")

new_price = 39000


def show_state(conn: sqlite3.Connection):
    rows = conn.execute("""
        SELECT id, brand, price
        FROM cars
        WHERE id IN (1, 4)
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
    deleted = conn.execute("""
        DELETE FROM cars
        WHERE id = ?
    """, (4,))

    if deleted.rowcount != 1:
        raise ValueError("Volvo не знайдено")

    print("Після видалення:")
    show_state(conn)

    # Друга операція
    updated = conn.execute("""
        UPDATE cars
        SET price = ?
        WHERE id = ?
    """, (new_price, 1))

    if updated.rowcount != 1:
        raise ValueError("Jeep не знайдено")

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