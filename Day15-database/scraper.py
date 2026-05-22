# Import custom settings from a 'config.py' file and standard browser/data tools
from config import HEADLESS, IMPLICIT_WAIT, PAGE_LOAD_TIME_OUT, PRODUCT_LIST_FILE, CHROME_OPTIONS, PERFORMANCE_PREFERENCE
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import json
from datetime import datetime

def driver_setup():
    """Initialize and return a configured Chrome WebDriver."""
    options = Options()

    # Apply all browser arguments from config
    for argument in CHROME_OPTIONS:
        options.add_argument(argument)

    # Apply performance preferences (disable images & notifications)
    options.add_experimental_option("prefs", PERFORMANCE_PREFERENCE)

    # Launch browser and set safety timeouts from config
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(IMPLICIT_WAIT)
    driver.set_page_load_timeout(PAGE_LOAD_TIME_OUT)

    return driver


def single_product_scraper(driver, products):
    """Navigate to a product page and return its scraped data as a dictionary."""

    # Navigate to the product's individual page
    driver.get(products["url"])

    # Dynamically resolve the selector type from the JSON string (e.g. "CLASS_NAME" → By.CLASS_NAME)
    title_by = getattr(By, products["title_selector_type"])
    price_by = getattr(By, products["price_selector_type"])

    # Extract raw text from the page elements
    book_title = driver.find_element(title_by, products["title_selector"]).text
    price_text = driver.find_element(price_by, products["price_selector"]).text

    # Clean the price: remove the £ symbol and convert to a float
    price = float(price_text.strip("£"))

    # Return structured data — use live scraped title, not the static JSON name
    return {
        "product_id": products["id"],
        "product_name": book_title,
        "price": price,
        "time_stamp": datetime.now().strftime("%m/%d/%y %I:%M %p")
    }


def scrape_all_products(filename=PRODUCT_LIST_FILE):
    """Load all products from JSON, scrape each one, and return the results list."""
    try:
        # Read and parse the product list from disk
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Initialize the browser
        driver = driver_setup()
        results = []

        # Loop through every product; catch individual failures without stopping the run
        for product in data:
            try:
                result = single_product_scraper(driver, product)
                results.append(result)
                print(f"✓ Scraped: {result['product_name']}")
            except Exception as e:
                print(f"✗ Failed to scrape {product['name']}: {e}")

        # Close the browser and return the collected data
        driver.quit()
        return results

    except FileNotFoundError as e:
        print(f"Error: {e}")


# Main execution block — only runs when the script is called directly
if __name__ == "__main__":
    final_results = scrape_all_products()
    for product in final_results:
        print(product)
        