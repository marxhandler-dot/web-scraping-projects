# --- STEP 1: IMPORT TOOLS ---
# These are like 'apps' the program needs to work.
import sqlite3                      # Used to talk to a database (a digital filing cabinet).
import json                         # Used to read lists of data stored in text files.
from scraper import scrape_all_products  # A custom tool to go online and grab current prices.
from datetime import datetime       # Used to record the exact date and time things happen.

# Create or open a database file named "price_tracker.db".
connection = sqlite3.connect("price_tracker.db")

# --- STEP 2: SETUP THE FILING SYSTEM ---
# This function creates the "folders" (tables) in our database if they don't exist yet.
def init_database(connection):
    cursor = connection.cursor()  # The 'cursor' is like a pen we use to write commands.

    # Create a table for basic product info (name, web link, and when it was added).
    cursor.execute("CREATE TABLE IF NOT EXISTS products_table(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, url TEXT NOT NULL, time_stamp TEXT NOT NULL)")
    # Create a table to keep a history of every price we ever record.
    cursor.execute("CREATE TABLE IF NOT EXISTS price_history_table(id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER NOT NULL, price REAL NOT NULL, time_stamp TEXT NOT NULL)")
    # Create a table to store special alerts when a price drops.
    cursor.execute("CREATE TABLE IF NOT EXISTS alerts_table(id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER NOT NULL, old_price REAL NOT NULL, new_price REAL NOT NULL, percentage_drop REAL NOT NULL, alert_status TEXT NOT NULL, time_stamp TEXT NOT NULL)")
    connection.commit()  # 'Commit' saves the changes permanently.

# --- STEP 3: ADDING PRODUCTS ---
# This puts a new product into the database and gives back its unique ID number.
def add_product(connection, name, url, time_stamp):
    cursor = connection.cursor()
    
    # Try to add the product; 'IGNORE' means if it's already there, don't double-add it.
    cursor.execute("INSERT OR IGNORE INTO products_table(name, url, time_stamp) VALUES(?, ?, ?)", (name, url, time_stamp))
    connection.commit()
    # Find the unique ID number the database assigned to this specific product.
    cursor.execute("SELECT id FROM products_table WHERE name = ?", (name,))
    result = cursor.fetchone()
    existing_id = result[0]
    return existing_id

# --- STEP 4: SAVING PRICE LOGS ---
# This saves a single price check into the history table.
def save_price_history(connection, product_id, price, time_stamp):
    cursor = connection.cursor()

    cursor.execute("INSERT INTO price_history_table(product_id, price, time_stamp) VALUES(?, ?, ?)", (product_id, price, time_stamp))
    connection.commit()
    
# --- STEP 5: LOOKING BACK AT PRICES ---
# This looks at the history and finds the very last price we recorded before today.
def get_last_price(connection, product_id):
    cursor = connection.cursor()

    # Look for the most recent price based on the time it was saved.
    cursor.execute("SELECT price FROM price_history_table WHERE product_id = ? ORDER BY time_stamp DESC LIMIT 1", (product_id,))
    last_price = cursor.fetchone()
    if last_price is not None:
        return last_price[0]  # Return the price if found.
    else:
        return None           # Return 'nothing' if there's no history.
   
# --- STEP 6: CREATING ALERTS ---
# This records the details of a price drop so we can act on it later.
def create_alert(connection, product_id, old_price, new_price, percentage_drop, alert_status, time_stamp):
    cursor = connection.cursor()

    cursor.execute("INSERT INTO alerts_table(product_id, old_price, new_price, percentage_drop, alert_status, time_stamp) VALUES(?, ?, ?, ?, ?, ?)", (product_id, old_price, new_price, percentage_drop, alert_status, time_stamp))
    connection.commit()

# --- STEP 7: SHOWING THE TRENDS ---
# This looks at all prices over time and prints out whether they went down.
def get_price_trends(connection, product_id):
    cursor = connection.cursor()

    # Combine the 'Products' and 'Price History' tables to show a full report.
    cursor.execute("SELECT products_table.name, price_history_table.price, price_history_table.time_stamp FROM products_table JOIN price_history_table ON products_table.id = price_history_table.product_id WHERE product_id = ? ORDER BY price_history_table.time_stamp ASC", (product_id,))
    history = cursor.fetchall()
    
    for i, rows in enumerate(history):
        current_price = float(rows[1])
        if i > 0:
            previous_price = float(history[i-1][1])
            # Math to calculate how much the price changed as a percentage.
            percent_drop = ((previous_price - current_price)/previous_price) * 100
            if previous_price > current_price:
                # If price is lower than before, print it with a down arrow emoji.
                print(f"{rows[2]}: {current_price:.2f} ⬇ {percent_drop:.2f}%")
            else:
                print(f"{rows[2]}: {current_price:.2f}")
        else:
            # The very first time we check a price, there's nothing to compare it to.
            print("This is the first recorded price.")

# --- STEP 8: THE MAIN ENGINE ---
# This is where the program actually starts running.
def main():
    print("Initializing database...")
    init_database(connection)
    print("✓ Tables created")

    print("Loading products...")
    try:
        # Open a text file called "products.json" that contains our list of items to track.
        with open("products.json", "r", encoding="utf-8") as file:
            data = json.load(file)
        for products in data:
            # Add each product from the file into our database.
            add_product(connection, products['name'], products['url'], datetime.now().strftime("%m/%d/%y %I:%M %p"))
            print("✓ products loaded")
                 
        print("Scraping current prices...")
        # Go to the websites and get the real-time prices right now.
        products_results = scrape_all_products()
        disc_counter = 0 # Keeps track of how many discounts we find.
        
        for prices in products_results:
            # 1. Save the current price into history.
            save_price_history(connection, prices['product_id'], prices['price'], prices['time_stamp'])
            # 2. Get the previous price to see if it changed.
            prev_price = get_last_price(connection, prices['product_id'])
            curr_price = prices['price']
            
            if prev_price is not None:
                if prev_price > curr_price:
                    # If it's cheaper now, calculate the drop and create an alert.
                    percentage_drop = ((prev_price - curr_price)/prev_price) * 100
                    print(f"{prices['product_name']}: £{curr_price:.2f} (was £{prev_price:.2f}) - {percentage_drop:.2f}% change")
                    create_alert(connection, prices['product_id'], prev_price, curr_price, percentage_drop, "pending", prices['time_stamp'])
                    disc_counter += 1
                elif prev_price == curr_price:
                    print(f"{prices['product_name']}: £{curr_price:.2f} (no change)")
                else:
                    print(f"{prices['product_name']}: £{curr_price:.2f} (increased)")
            else:
                print("No recent price history was found.")
        
        # Print a summary of findings.
        print(f"""
=== Alerts Generated ===
{disc_counter} price drop detected!
""")        
        print("=== Price Trends ===")
        # Finally, show the full history for every product we just checked.
        for trends in products_results:
            print(f"Product: {trends['product_name']}")
            get_price_trends(connection, trends['product_id'])

    except FileNotFoundError as e:
        # Error handling if the "products.json" file is missing.
        print(f"X products not loaded: {e}")
    finally:
        # Always close the database connection when finished.
        connection.close()
        
# This line ensures the 'main' function runs only when this specific file is opened.
if __name__ == "__main__":
    main()
