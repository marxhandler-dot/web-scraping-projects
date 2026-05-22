# Import Selenium tools
from selenium import webdriver
from selenium.webdriver.common.by import By


# Start Chrome browser
driver = webdriver.Chrome()

# Open a page with multiple buttons and table elements
driver.get("https://the-internet.herokuapp.com/challenging_dom")


# Print section header
print("=== Form Automation Challenge ===")


# Click different colored buttons
driver.find_element(By.CSS_SELECTOR, ".button").click()
print("Clicked blue button")

driver.find_element(By.CSS_SELECTOR, ".button.alert").click()
print("Clicked red button")

driver.find_element(By.CSS_SELECTOR, ".button.success").click()
print("Clicked green button")


# Find all "Edit" buttons in the table
edit_btns = driver.find_elements(By.CSS_SELECTOR, "[href='#edit']")

# Click the first 3 edit buttons
for index, buttons in enumerate(edit_btns[:3], start=1):

    buttons.click()

    # Print which row was edited
    print(f"Edited row {index}")


# Close browser
driver.quit()

# Completion message
print("The Form Automation Challenge has been successfully completed!")