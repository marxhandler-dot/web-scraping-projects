# Import Selenium WebDriver so Python can control a web browser
from selenium import webdriver

# Import time to allow delays between actions
import time


# Launch a Chrome browser controlled by Selenium
driver = webdriver.Chrome()


# List of websites we want the automated browser to visit
# Each item is a dictionary storing the site name and URL
web_sites = [{"name": "python.org", "url": "https://www.python.org"}, 
             {"name": "github.com", "url": "https://www.github.com"},
             {"name": "stackoverflow.com", "url": "https://www.stackoverflow.com"}]


# Loop through each website in the list
for web in web_sites:

    # Open the website in the browser
    driver.get(web['url'])

    # Print which website we are currently visiting
    print(f"Now visiting: {web['name']}")

    # Display the webpage title
    print(driver.title)

    # Show the current URL being visited
    print(f"Current URL: {web['url']}")

    # Pause for 5 seconds so the page can load and be observed
    time.sleep(5)
    

    # Navigate one page backward in browser history
    # Similar to clicking the browser's "Back" button
    driver.back()

    # Print the page title after going back
    print(driver.title)


    # Navigate forward again in browser history
    # Similar to clicking the browser's "Forward" button
    driver.forward()

    # Print the page title after moving forward
    print(driver.title)


    # Refresh the current webpage
    # Equivalent to pressing the browser refresh button
    driver.refresh()

    # Print the page title after refreshing
    print(driver.title)


# Close the browser after all sites have been tested
driver.quit()

# Print confirmation that the navigation automation finished
print("The navigation test finished successfully!")