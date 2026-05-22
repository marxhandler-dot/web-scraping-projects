# Import Selenium and waiting tools
from selenium import webdriver
from selenium.webdriver.common.by import By

# WebDriverWait allows us to wait for specific conditions before continuing
from selenium.webdriver.support.wait import WebDriverWait

# expected_conditions defines what we are waiting for (clickable, visible, etc.)
from selenium.webdriver.support import expected_conditions as EC

import time


# Start browser
driver = webdriver.Chrome()

# Create a reusable wait helper (wait up to 20 seconds)
wait_helper = WebDriverWait(driver, 20)


# Open a page where content loads dynamically
driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

# Wait until the "Start" button exists before interacting
start = wait_helper.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#start button")))

# Click the button to trigger loading
start.click()

# Wait until the result text becomes visible
text_result = wait_helper.until(EC.visibility_of_element_located((By.ID, "finish")))

# Print the loaded text
print(text_result.text)


# Navigate to another page with dynamic controls
driver.get("https://the-internet.herokuapp.com/dynamic_controls")

# Wait until the enable button is clickable, then click it
enable_button = wait_helper.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#input-example button")))
enable_button.click()

# Wait until the input field becomes usable
input_field = wait_helper.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#input-example input")))

# Type text into the now-enabled field
input_field.send_keys("For Democracy!")

print(f"The text was written successfully!")


# Close browser
driver.quit()

# Completion message
print("The Explicit Waits Practice is complete!")