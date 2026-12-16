from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("catalog.db")


cars = [
    (1, "Jeep", 2015, 45000),
    (2, "Subaru", 2020, 40000),
    (3, "BMW", 2023, 60000),
    (4, "Volvo", 2018, 35000),
]

products = [
    (1, "Milk", 90),
    (2, "Meat", 250),
    (3, "Juice", 120),
    (4, "Bread", 50)
]


conn = sqlite3.connect(DB_PATH)

try:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS cars (
            id INTEGER PRIMARY KEY,
            brand TEXT NOT NULL,
            year INTEGER NOT NULL CHECK (year BETWEEN 1900 AND 2027),
            price INTEGER NOT NULL CHECK (price > 0)
        )
    """)

    conn.executemany("""
        INSERT INTO cars (id, brand, year, price)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(id) DO NOTHING
    """, cars)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price INTEGER NOT NULL CHECK (price > 0)
            )
    """)
    
    conn.executemany("""
        INSERT INTO products (id, name, price)
        VALUES (?, ?, ?)
        ON CONFLICT(id) DO NOTHING
    """, products)

    conn.commit()

    print("Базу підготовлено")

finally:
     conn.close()