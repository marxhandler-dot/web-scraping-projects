# Import Selenium tools for browser automation and element selection
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import Keys so we can simulate keyboard actions like pressing Enter
from selenium.webdriver.common.keys import Keys

# Import time to pause execution for page loading
import time


# Launch a Chrome browser controlled by Selenium
driver = webdriver.Chrome()

# Open DuckDuckGo search engine
driver.get("https://duckduckgo.com")


# Locate the search input field using its "name" attribute
search_field = driver.find_element(By.NAME, "q")

# Type a search query into the search box
search_field.send_keys("Python programming")

# Simulate pressing the Enter key to perform the search
search_field.send_keys(Keys.ENTER)

# Wait for results to load
time.sleep(3)


# Find all result titles using a CSS selector
# Each result title is a clickable link element
result_titles = driver.find_elements(By.CSS_SELECTOR, "[data-testid='result-title-a']")

# Take only the first 5 results
top_5_titles = result_titles[:5]


# Print formatted output
print("\n=== DuckDuckGo Search Results ===")
print("\nTop 5 Results:")

# Loop through the top results and display their titles
for index, titles in enumerate(top_5_titles, start=1):
    print(f"{index}. {titles.text}")


# Close the browser
driver.quit()

# Print completion message
print("The Automated Search & Extract Challenge is complete!")