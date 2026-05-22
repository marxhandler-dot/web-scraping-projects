# Import Selenium's webdriver module
# WebDriver allows Python to control a real web browser automatically
from selenium import webdriver

# Import the time module so we can pause the program briefly
import time


# Create a browser instance using Google Chrome
# This launches a new Chrome window that Selenium can control
driver = webdriver.Chrome()

# Tell the browser to open the Python official website
driver.get("https://www.python.org")

# Print the title of the webpage currently loaded
# Example output: "Welcome to Python.org"
print(driver.title)

# Pause the script for half a second
# This lets us briefly see the page before it closes
time.sleep(0.5)

# Close the browser window and end the automated session
driver.quit()

# Print confirmation that the automation worked
print("Browser automation worked successfully!")