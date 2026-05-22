# Import Selenium WebDriver and element locator tools
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import time to slow down actions for visibility
import time


# Start Chrome browser
driver = webdriver.Chrome()

# Open a test page designed for practicing button interactions
driver.get("https://the-internet.herokuapp.com/add_remove_elements/")


# Locate the "Add Element" button using a CSS selector
button = driver.find_element(By.CSS_SELECTOR, ".example button")


# Click the button 5 times
for i in range(1,6):

    # Each click adds a "Delete" button to the page
    button.click()

    # Print the current click count
    print(f"{i} Click")

    # Pause briefly between clicks
    time.sleep(1)


# Find all newly created "Delete" buttons
delete_buttons = driver.find_elements(By.CLASS_NAME, "added-manually")

# Print how many delete buttons were created
print(f"The number of delete buttons created: {len(delete_buttons)}")


# Loop through each delete button and click it
for delete in delete_buttons:

    # Clicking removes the button from the page
    delete.click()

    # Pause to observe the removal
    time.sleep(2)


# Check how many delete buttons remain after removal
gone_buttons = driver.find_elements(By.CLASS_NAME, "added-manually")

# Print remaining button count (should be 0)
print(f"Number of delete button remained: {len(gone_buttons)}")


# Small pause before closing browser
time.sleep(1)

# Close the browser
driver.quit()

# Print completion message
print("The clicking demo is finished!")