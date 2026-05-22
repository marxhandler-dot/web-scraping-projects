# --- STEP 1: PREPARING THE TOOLS ---
# Import the 'sqlite3' tool to work with databases (like digital spreadsheets).
import sqlite3
# Import the 'datetime' tool to help the computer handle dates and times.
from datetime import datetime

# --- STEP 2: CONNECTING TO THE DATABASE ---
# Create or open a file named "intro_sql.db" to act as our digital filing cabinet.
connection = sqlite3.connect("intro_sql.db")

# Create a 'cursor', which is like a digital pen used to write instructions to the database.
cursor = connection.cursor()

# --- STEP 3: CREATING A TABLE ---
# Create a table named 'book_data' to store book info, but only if it doesn't already exist.
# We define specific columns: an ID number, Title, Price, Rating, and a Timestamp.
cursor.execute("CREATE TABLE IF NOT EXISTS book_data(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, price REAL NOT NULL, rating REAL NOT NULL, timestamp TEXT NOT NULL)")

# --- STEP 4: ADDING DATA ---
# Insert a specific book into our table. The '?' symbols are placeholders for the data that follows.
cursor.execute("INSERT INTO book_data(title, price, rating, timestamp) VALUES(?, ?, ?, ?)", ("helldivers", 30.4, 5, "04/06/26 04:55 AM"))

# Save the changes permanently. Without 'commit', the data wouldn't actually be saved to the file.
connection.commit()

# --- STEP 5: READING THE DATA ---
# Ask the database to "Select Everything" (*) from our book table.
cursor.execute("SELECT * FROM book_data")

# Pull all the results we found into a list called 'rows'.
rows = cursor.fetchall()

# Go through the list one by one and print each book's information to the screen.
for row in rows:
    print(f"{row}")

# --- STEP 6: CLEANING UP ---
# Close the connection to the file to keep things tidy and prevent data errors.
connection.close()

# Print a final message to show the script has finished its job.
print("The SQLite basics have concluded.")
