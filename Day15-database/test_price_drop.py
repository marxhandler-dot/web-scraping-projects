import sqlite3
from datetime import datetime

connection = sqlite3.connect("price_tracker.db")

cursor = connection.cursor()

cursor.execute("INSERT INTO price_history_table(product_id, price, time_stamp) VALUES(? ,?, ?)", (1, 100.00, datetime.now().strftime("%m/%d/%y %I:%M %p")))

connection.commit()

connection.close()

print("Price drop successfully recorded.")