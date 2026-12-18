from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("catalog.db")

car_id = 3


conn = sqlite3.connect(
    DB_PATH,
    autocommit=False
)

try:
    cursor = conn.execute("""
        DELETE FROM cars
        WHERE id = ?
    """, (car_id,))

    if cursor.rowcount == 0:
        conn.rollback()
        print("Car not found")
    else:
        conn.commit()

        print("Car deleted successfully")
        print("Deleted rows:", cursor.rowcount)

    cars = conn.execute("""
        SELECT id, brand, year, price
        FROM cars
        ORDER BY id
    """).fetchall()

    for car in cars:
        print(car)

except sqlite3.Error as error:
    conn.rollback()
    print("Database error:", error)
    raise

finally:
    conn.close()