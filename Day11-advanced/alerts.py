# Import Selenium tools for browser automation
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import time (not heavily used here but available if needed)
import time


# Launch Chrome browser
driver = webdriver.Chrome()

# Open page that contains JavaScript alert examples
driver.get("https://the-internet.herokuapp.com/javascript_alerts")


# TEST 1: Simple alert box
# Click the first button to trigger a basic alert
driver.find_element(By.CSS_SELECTOR, "[style*='list-style-type'] li:nth-child(1) button").click()

# Switch control to the alert popup
js_alert = driver.switch_to.alert

# Print the message shown in the alert
print(js_alert.text)

# Accept (click OK) on the alert
js_alert.accept()

# Verify result text displayed on the page
result_alert = driver.find_element(By.ID, "result")
print(result_alert.text)



# TEST 2: Confirm alert (OK option)
driver.find_element(By.CSS_SELECTOR, "[style*='list-style-type'] li:nth-child(2) button").click()

# Switch to confirm alert
js_confirm = driver.switch_to.alert

# Accept (OK)
js_confirm.accept()

# Print result after confirmation
result_confirm = driver.find_element(By.ID, "result")
print(result_confirm.text)



# TEST 3: Confirm alert (Cancel option)
driver.find_element(By.CSS_SELECTOR, "[style*='list-style-type'] li:nth-child(2) button").click()

# Dismiss (Cancel) the alert
driver.switch_to.alert.dismiss()

# Print result after cancellation
result_cancel = driver.find_element(By.ID, "result")
print(result_cancel.text)



# TEST 4: Prompt alert (input + submit)
driver.find_element(By.CSS_SELECTOR, "[style*='list-style-type'] li:nth-child(3) button").click()

# Switch to prompt alert
js_prompt = driver.switch_to.alert

# Type text into the alert input field
js_prompt.send_keys("AI will enslave us all!")

# Accept the prompt (submit input)
js_prompt.accept()

# Print result after submitting input
result_prompt = driver.find_element(By.ID, "result")
print(result_prompt.text)


# Close browser
driver.quit()

# Completion message
print("The demonstration for handling browser alerts has been successfully concluded.")