# Import Selenium tools for browser automation
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import Keys to simulate keyboard input
from selenium.webdriver.common.keys import Keys

# Import time for delays
import time


# Launch Chrome browser
driver = webdriver.Chrome()

# Open Google homepage
driver.get("https://www.google.com")


# Try to handle the cookie consent popup (if it appears)
try:

    # Locate the "Accept" button by ID and click it
    popup_button = driver.find_element(By.ID, "L2AGLb")
    popup_button.click()

# If the popup does not appear, ignore the error
except Exception as e:
    pass


# Locate the search box
search = driver.find_element(By.NAME, "q")

# Type a search query
search.send_keys("Python web scraping.")

# Small delay before submitting
time.sleep(1)


# Press Enter to perform the search
search.send_keys(Keys.ENTER)

# Wait for results page to load
time.sleep(5)


# Print the title of the results page
print(driver.title)


# Close the browser
driver.quit()

# Print completion message
print("The typing demo is finished!")