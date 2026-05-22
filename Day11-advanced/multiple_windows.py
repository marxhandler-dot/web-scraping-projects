# Import Selenium tools
from selenium import webdriver
from selenium.webdriver.common.by import By


# Launch Chrome browser
driver = webdriver.Chrome()

# Open page that creates new browser windows
driver.get("https://the-internet.herokuapp.com/windows")


# Store the current (main) window ID
current_browser = driver.current_window_handle


# Click link that opens a new window
driver.find_element(By.CSS_SELECTOR, "[href*='/windows/new']").click()


# Get all open window IDs
opened_windows = driver.window_handles

# Print how many windows are open
print(f"The number of opened windows is: {len(opened_windows)}")


# Loop through all windows
for windows in opened_windows:

    # If it's not the original window, switch to it
    if windows != current_browser:

        driver.switch_to.window(windows)

        # Print details of the new window
        print(f"Page Title: {driver.title}")
        print(f"Current URL: {driver.current_url}")

        # Close the new window
        driver.close()


# Switch back to the original window
driver.switch_to.window(current_browser)

print("The driver has switched back to the main window.")


# Close browser completely
driver.quit()

# Completion message
print("The demonstration for managing multiple browser windows has been successfully concluded.")