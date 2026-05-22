# Import browser tools, finding-methods, CSV saving, and a timer
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import csv
import time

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

print("=== Fast Headless Scraper ===")

# Prepare a list for our data, the web address template, and a start timer
scraped_books = []
base_url = "https://books.toscrape.com/catalogue/page-{}.html"
time_start = time.time()

# Loop through the first 10 pages of the website
for page_num in range(1, 11):
    driver.get(base_url.format(page_num)) # Go to the specific page number

    # Find all "book boxes" (articles) on the current page
    books_list = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    # For every book box found, extract the specific details inside it
    for book in books_list:
        # Get the full title and the price text from within that one box
        title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        price = book.find_element(By.CSS_SELECTOR, ".price_color").text
        # Save this book's info as a pair in our master list
        scraped_books.append({"title": title, "price": price})

    # Show progress in the console for each page completed
    print(f"Scraping page {page_num}... ✓ ({len(books_list)} books)")

# Stop the timer and calculate the items-per-second speed
time_end = time.time()
total_time = time_end - time_start
book_speed = len(scraped_books) / total_time

# Create a new Spreadsheet-style (CSV) file and save all gathered data into it
with open("fast_scrape.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["title", "price"])
    writer.writeheader()   # Create the top labels: "title" and "price"
    writer.writerows(scraped_books) # Fill in all the book rows

# Display the final performance summary
print("\nPerformance Stats:")
print(f"Total books: {len(scraped_books)}")
print(f"Time taken: {total_time:.2f} seconds")
print(f"Speed: {book_speed:.2f} books/second")
print("Data saved to: fast_scrape.csv")

# Close the browser and end the process
driver.quit()
