# Import Selenium tools
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import Chrome options for performance tweaks
from selenium.webdriver.chrome.options import Options

# Import time for measuring execution speed
import time


# Configure optimized browser settings
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1200,700")

# Disable image loading for faster scraping
options.add_experimental_option("prefs", {"profile.managed_default_content_settings.images": 2})


# Launch optimized Chrome browser
driver = webdriver.Chrome(options=options)

# Set maximum page load timeout
driver.set_page_load_timeout(30)

# Set implicit wait for elements
driver.implicitly_wait(10)


# Record start time
start_time = time.time()


# Base URL pattern for multiple pages
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

# List to store scraped titles
scraped_books = []

# Number of pages to scrape
total_pages = 10


# Loop through each page
for page_num in range(1, total_pages + 1):

    print(f"Page {page_num} is being scraped")

    # Build page URL
    page_url = base_url.format(page_num)

    # Open page
    driver.get(page_url)

    # Find all book titles
    book_titles = driver.find_elements(By.CSS_SELECTOR, "h3 a")

    # Extract titles and store them
    for titles in book_titles:
        books = titles.get_attribute('title')
        scraped_books.append(books)


# Print total books found
print(f"Number of Books found: {len(scraped_books)}")


# Record end time
end_time = time.time()

# Calculate total and average time
total_time = end_time - start_time
avg_time = total_time/total_pages


# Close browser
driver.quit()


# Print performance results
print("=== Performance Results ===")
print(f"Time Started: {start_time:.2f}")
print(f"Time Ended: {end_time:.2f}")
print(f"Total Time: {total_time:.2f}")
print(f"Average time per page: {avg_time:.2f}")

print("The demonstration for Performance Optimization has been successfully concluded")