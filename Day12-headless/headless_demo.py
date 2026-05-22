# Import Selenium tools
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import Chrome options to enable headless mode
from selenium.webdriver.chrome.options import Options


# Configure browser to run without opening a visible window
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1200,700")

# Print status message
print("The browser is running ")


# Launch Chrome in headless mode
driver = webdriver.Chrome(options=options)

# Set implicit wait for element loading
driver.implicitly_wait(10)

# Open the book website
driver.get("https://books.toscrape.com/")


# Find all book title elements
book_titles = driver.find_elements(By.CSS_SELECTOR, "h3 a")

# Print how many books were found
print(f"Book Titles Found: {len(book_titles)}")

# Print the first 5 book titles
for titles in book_titles[:5]:
    print(f"Book Title: {titles.get_attribute('title')}")


# Close browser
driver.quit()

# Completion message
print("The demonstration for Headless Chrome has been successfully concluded.")