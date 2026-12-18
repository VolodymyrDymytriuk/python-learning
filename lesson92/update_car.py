from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("catalog.db")

car_id = 999
new_price = 42000


conn = sqlite3.connect(
    DB_PATH,
    autocommit=False
)

try:
    cursor = conn.execute(
        "UPDATE cars SET price = ? WHERE id = ?",
        (new_price, car_id)
    )

    print("rowcount =", cursor.rowcount)

    if cursor.rowcount == 0:
        conn.rollback()
        print("Car not found")
    else:
        conn.commit()
        print("Ціну збережено")

except sqlite3.Error:
    conn.rollback()
    raise

finally:
    conn.close()