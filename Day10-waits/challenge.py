# Import Selenium tools for browser automation
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import tools for waiting (not heavily used here but included)
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Import time for pauses between scrolls
import time


# Launch Chrome browser
driver = webdriver.Chrome()

# Open a page that loads more content as you scroll
driver.get("https://the-internet.herokuapp.com/infinite_scroll")


# Print header for clarity
print("=== Infinite Scroll Test ===")

# Scroll down the page multiple times
for i in range(1, 6):

    # Execute JavaScript to scroll down 500 pixels
    driver.execute_script("window.scrollBy(0, 500)")

    # Wait for new content to load
    time.sleep(3)

    # Find all dynamically loaded paragraphs
    loaded_elements = driver.find_elements(By.CLASS_NAME, "jscroll-added")

    # Print how many paragraphs are currently visible
    print(f"Scroll {i}: {len(loaded_elements)} paragraphs visible.")


# Print total number of loaded paragraphs after scrolling
print(f"Total paragraphs loaded: {len(loaded_elements)}")


# Close browser
driver.quit()

# Completion message
print("The Scrape Infinite Scroll Challenge is complete!")