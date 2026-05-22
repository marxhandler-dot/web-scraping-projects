# Import browser tools, finding-methods, CSV saving, and a timer
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import sqlite3
from datetime import datetime

connection = sqlite3.connect("sql_data.db")
cursor = connection.cursor()

# Configure the browser's "brain" before it starts
options = Options()
options.add_argument("--headless")           # Run in the background (no window)
options.add_argument("--disable-gpu")        # Turn off graphics to save power
options.add_argument("--no-sandbox")         # Required for certain security environments
options.add_argument("--window-size=1920,1080") # Set the virtual screen size
# Block images from loading to make the scraping much faster
options.add_experimental_option("prefs", {
    "profile.managed_default_content_settings.images": 2
})

# Launch the browser and set safety wait-times for loading and searching
driver = webdriver.Chrome(options=options)
driver.set_page_load_timeout(30)
driver.implicitly_wait(10)

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

cursor.execute("CREATE TABLE IF NOT EXISTS book_data(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, price REAL NOT NULL, rating REAL NOT NULL, time_stamp TEXT NOT NULL)")

cursor.execute("DELETE FROM book_data")

print("=== Scraping to Database ===")
# Loop through the first 10 pages of the website
for page_num in range(1, 8):
    driver.get(base_url.format(page_num)) # Go to the specific page number

    # Find all "book boxes" (articles) on the current page
    books_list = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    # For every book box found, extract the specific details inside it
    for book in books_list:
        title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        price = book.find_element(By.CSS_SELECTOR, ".price_color").text
        cleaned_price = float(price.strip('£'))
        rating = book.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class").split()[1]
        time_stamp = datetime.now().strftime("%m/%d/%y %I:%M %p")
        cursor.execute("INSERT INTO book_data(title, price, rating, time_stamp) VALUES(? ,?, ?, ?)", (title, cleaned_price, rating, time_stamp))
    connection.commit()
    # Show progress in the console for each page completed
    print(f"Scraping page {page_num}... ✓ ({len(books_list)} books)")

cursor.execute("SELECT * FROM book_data ORDER BY price ASC;")
book_rows = cursor.fetchall()

print(f"Saved {len(book_rows)} books to database")

print("=== Top 5 Cheapest Books ===")
for i, row in enumerate(book_rows[:5], start=1):
    print(f"{i}. {row[1]} - £{row[2]}")

print(f"Total books in database: {len(book_rows)}")

connection.close()
# Close the browser and end the process
driver.quit()