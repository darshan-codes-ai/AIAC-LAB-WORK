import sqlite3
import sys
from pathlib import Path


DATABASE = Path(__file__).with_name("products.db")
SAMPLE_PRODUCTS = [
    (1, "Laptop", 52000),
    (2, "Headphones", 1299),
    (3, "Backpack", 799),
    (4, "Notebook", 120),
    (5, "Water Bottle", 350),
    (6, "Mouse", 499),
]


def display_products(title, query):
    print(f"\n{title}")
    print("Product_ID | Product_Name         | Price")
    with sqlite3.connect(DATABASE) as connection:
        for product_id, name, price in connection.execute(query):
            print(f"{product_id:<10} | {name:<20} | ₹{price:,.2f}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    with sqlite3.connect(DATABASE) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS Products (
                Product_ID INTEGER PRIMARY KEY,
                Product_Name TEXT,
                Price REAL
            )
            """
        )
        product_count = connection.execute(
            "SELECT COUNT(*) FROM Products"
        ).fetchone()[0]
        if product_count == 0:
            connection.executemany(
                "INSERT INTO Products (Product_ID, Product_Name, Price) VALUES (?, ?, ?)",
                SAMPLE_PRODUCTS,
            )

    all_products_query = (
        "SELECT Product_ID, Product_Name, Price FROM Products"
    )
    expensive_products_query = (
        "SELECT Product_ID, Product_Name, Price FROM Products WHERE Price > 500"
    )

    print("Query 1: SELECT Product_ID, Product_Name, Price FROM Products;")
    display_products("All products:", all_products_query)
    print(
        "\nQuery 2: SELECT Product_ID, Product_Name, Price "
        "FROM Products WHERE Price > 500;"
    )
    display_products("Products priced above ₹500:", expensive_products_query)


if __name__ == "__main__":
    main()
