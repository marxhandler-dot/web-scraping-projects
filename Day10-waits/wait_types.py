# Import Selenium and waiting tools
from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time


# Launch browser
driver = webdriver.Chrome()


# Set an implicit wait
# This tells Selenium to wait up to 3 seconds when searching for elements
driver.implicitly_wait(3)

print("The wait has been set.")


# Open dynamic page
driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")


# Explicit wait: wait for start button to become visible
start_button = WebDriverWait(driver,20).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#start button")))
start_button.click()


# Explicit wait: wait for result text to appear
text_result = WebDriverWait(driver,20).until(EC.visibility_of_element_located((By.ID, "finish")))

# Print the result
print(text_result.text)


# Pause the script manually using sleep
time.sleep(3)

print("Script paused via sleep; please wait for it to resume.")


# Close browser
driver.quit()

print("The wait demonstration is complete")