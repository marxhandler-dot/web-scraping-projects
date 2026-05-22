# Import Selenium tools
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import Keys (not used here but available for keyboard actions)
from selenium.webdriver.common.keys import Keys

# Import time for delays
import time


# Launch Chrome browser
driver = webdriver.Chrome()

# Open a demo login page
driver.get("https://the-internet.herokuapp.com/login")


# Locate the username and password input fields by their IDs
username = driver.find_element(By.ID, "username")
password = driver.find_element(By.ID, "password")

# Type login credentials into the fields
username.send_keys("tomsmith")
password.send_keys("SuperSecretPassword!")


# Locate the login button and click it
log_in = driver.find_element(By.CSS_SELECTOR, ".radius")
log_in.click()


# After login, locate a message element and print its text
message = driver.find_element(By.CLASS_NAME, "subheader")
print(message.text)


# Wait before closing browser so result can be seen
time.sleep(3)

# Close the browser
driver.quit()

# Print completion message
print("The form submission demo is finished!")