from config import HEADLESS, IMPLICIT_WAIT, PAGE_LOAD_TIME_OUT, PRODUCT_LIST_FILE, CHROME_OPTIONS, PERFORMANCE_PREFERENCE
from scraper import driver_setup
from selenium.webdriver.common.by import By
from datetime import datetime

def main_scraper(pages):
    driver = driver_setup()
    base_url = "https://books.toscrape.com/catalogue/page-{}.html"
    scraped_books = []
    for page_num in range(1, pages+1):
        # Tell the browser to visit the specific page URL.
        driver.get(base_url.format(page_num)) 

        # Look at the webpage and find every "article" box that represents a book.
        books_list = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

        # For every book box we found on this page:
        for book in books_list:
            url = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("href")
            # 1. Grab the full title of the book.
            title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
            # 2. Grab the price text (e.g., "£12.34").
            price = book.find_element(By.CSS_SELECTOR, ".price_color").text
            # 3. Remove the '£' symbol and turn the price into a number (like 12.34) so we can do math.
            cleaned_price = float(price.strip('£'))
            # 4. Grab the star rating from the "class" name of the element.
            rating = book.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class").split()[1]
            # 5. Get the current date and time.
            time_stamp = datetime.now().strftime("%m/%d/%y %I:%M %p")
            books_result = {"name": title,
                            "url": url,
                            "price": cleaned_price,
                            "time_stamp": time_stamp}
            scraped_books.append(books_result)
    driver.quit()
    return scraped_books