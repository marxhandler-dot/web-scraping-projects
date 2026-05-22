# Import Selenium and waiting tools
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time


# Start browser
driver = webdriver.Chrome()

# Create a wait helper (wait up to 30 seconds)
wait_helper = WebDriverWait(driver, 30)


# Open dynamic loading page
driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

# Wait for start button to appear and click it
start_button = wait_helper.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#start button")))
start_button.click()

print("Loading sequence initiated.")


# Wait until the loading spinner disappears
# This ensures the content has finished loading
wait_helper.until(EC.invisibility_of_element_located((By.ID, "loading")))

print("Loading sequence is complete!")


# Wait until the result text becomes visible
text_result = wait_helper.until(EC.visibility_of_element_located((By.ID, "finish")))

# Print the loaded result
print(text_result.text)


# Close browser
driver.quit()

print("The Loading Spinner demonstration has concluded successfully!")