# Import Selenium tools
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import Select class for handling dropdown elements
from selenium.webdriver.support.ui import Select

# Import time for small delay
import time


# Launch Chrome browser
driver = webdriver.Chrome()

# Open dropdown test page
driver.get("https://the-internet.herokuapp.com/dropdown")


# Locate dropdown element by ID
dropdown_element = driver.find_element(By.ID, "dropdown")

# Wrap the element with Select to enable dropdown actions
dropdown = Select(dropdown_element)


# Select option by visible text
dropdown.select_by_visible_text("Option 1")

# Retrieve currently selected option
selected_by_text = dropdown.first_selected_option
print(selected_by_text.text)


# Select option by value attribute
dropdown.select_by_value("2")

# Retrieve selected option again
selected_by_value = dropdown.first_selected_option
print(selected_by_value.text)


# Get all available options in the dropdown
all_options = dropdown.options

# Print each option's text
for options in all_options:
    print(options.text)
    

# Pause briefly before closing
time.sleep(1)

# Close browser
driver.quit()

# Completion message
print("The demonstration for handling dropdowns has been successfully completed.!")