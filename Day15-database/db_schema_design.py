import sqlite3
from datetime import datetime

connection = sqlite3.connect("data_schema.db")
cursor = connection.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS products_table(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE NOT NULL, url TEXT NOT NULL, category TEXT NOT NULL, time_stamp TEXT NOT NULL)")
cursor.execute("CREATE TABLE IF NOT EXISTS price_history_table(id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER NOT NULL, price REAL NOT NULL, time_stamp TEXT NOT NULL)")
cursor.execute("CREATE TABLE IF NOT EXISTS alerts_table(id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER NOT NULL, old_price REAL NOT NULL, new_price REAL NOT NULL, percentage_drop REAL NOT NULL, alert_status TEXT NOT NULL, time_stamp TEXT NOT NULL)")

cursor.execute("INSERT OR IGNORE INTO products_table(name, url, category, time_stamp) VALUES(?, ?, ?, ?)", ("A Light in the Attic", "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html", "Book", "4/13/2026 12:06 AM "))
cursor.execute("INSERT INTO price_history_table(product_id, price, time_stamp) VALUES(?, ?, ?)", (1, 50.5, "4/13/2026 1:21 AM "))

connection.commit()
cursor.execute("SELECT * FROM products_table JOIN price_history_table ON products_table.id = price_history_table.product_id ORDER BY price_history_table.time_stamp DESC LIMIT 1")
book_rows = cursor.fetchall()

for row in book_rows:
    print(f"""
Book name: {row[1]}
URL: {row[2]}
Category: {row[3]}
Bookscraped Date and Time: {row[4]}
Price: {row[7]}
Price Scraped Date and Time: {row[8]}
          """)

connection.close()
print("The database schema design tutorial is complete.")