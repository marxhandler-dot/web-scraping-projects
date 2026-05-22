# Import Selenium's WebDriver so Python can control a browser
from selenium import webdriver

# Import By so we can locate elements on the webpage
# (ID, class name, tag name, CSS selector, etc.)
from selenium.webdriver.common.by import By

# Import time so we can pause the script before closing the browser
import time


# Start a new Chrome browser session controlled by Selenium
driver = webdriver.Chrome()


# Open the Python official website
driver.get("https://www.python.org")


# Locate the search input field using its HTML ID
# IDs are unique identifiers assigned to elements on a webpage
element = driver.find_element(By.ID, "id-search-field")

# Print the HTML tag name of the element (for example: input)
print(element.tag_name)



# Find an element using its CSS class name
# Many elements may share the same class
class_element = driver.find_element(By.CLASS_NAME, "introduction")

# Print all the visible text contained inside that element
print(class_element.text)



# Find ALL elements with the tag name "a"
# The <a> tag represents hyperlinks on webpages
tag_elements = driver.find_elements(By.TAG_NAME, "a")

# Print the total number of links found on the page
print(len(tag_elements))



# Locate a link by the visible text that appears on the page
# In this case, Selenium finds the link labeled "About"
link_element = driver.find_element(By.LINK_TEXT, "About")

# Print the actual URL that the link points to
# get_attribute allows us to read HTML attributes
print(link_element.get_attribute('href'))



# Locate an element using a CSS selector
# CSS selectors are a flexible way to target elements
select_element = driver.find_element(By.CSS_SELECTOR, ".main-header")

# Print the text inside the selected element
print(select_element.text)



# Find a container element that holds a list of events
container_element = driver.find_element(By.CLASS_NAME, "event-widget")

# Inside that container, find all list items (<li>)
# Each list item represents a separate event
event_elements = container_element.find_elements(By.TAG_NAME, "li")


# Print a header for the events section
print("=== Upcoming Python Events ===")


# Loop through each event and print its information
# enumerate allows us to number each event starting from 1
for i, events in enumerate(event_elements, start=1):

    # Find the event name (stored inside a link tag)
    name = events.find_element(By.TAG_NAME, "a")

    # Find the event date (stored inside a time tag)
    date = events.find_element(By.TAG_NAME, "time")

    # Print the event title
    print(f"Event {i}: {name.text}")

    # Print the event date
    print(f"Date: {date.text}")



# Print confirmation that the demo finished
print("The element-finding demo is finished!")


# Pause for 5 seconds so we can see the browser before it closes
time.sleep(5)


# Close the browser and end the automation session
driver.quit()