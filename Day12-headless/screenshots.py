# Import the tools needed to control a web browser and manage files
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import os

# Set up the names for your storage folder and the image files
folder = "screenshot"
file_name = "fullpage.png"
element_file_name = "element.png"
# Create the "screenshot" folder on your computer if it doesn't exist yet
os.makedirs("screenshot", exist_ok=True)
# Combine the folder and file names into complete destination paths
full_path = os.path.join(folder, file_name)
element_full_path = os.path.join(folder, element_file_name)

# Configure the browser settings (Options)
options = Options()
options.add_argument("--headless")  # Run in the background without opening a visible window
options.add_argument("--disable-gpu")  # Disable hardware acceleration (prevents bugs in headless mode)
options.add_argument("--no-sandbox")  # Bypass OS security layers (standard for automated environments)
options.add_argument("--window-size=1200,700")  # Set the virtual screen width and height
# Speed up loading by telling the browser not to download images while browsing
options.add_experimental_option("prefs", {"profile.managed_default_content_settings.images": 2})

# Launch the Chrome browser with the settings we just defined
driver = webdriver.Chrome(options=options)
# Tell the browser to visit the specific book store website
driver.get("https://books.toscrape.com/")
# Take a photo of the entire visible web page and save it to our folder
driver.save_screenshot(full_path)
print("A full-page screenshot has been saved!")

# Navigate to the second page of the book catalog
driver.get("https://books.toscrape.com/catalogue/page-2.html")
# Look for a specific section on the page (in this case, one individual book box)
located_element = driver.find_element(By.CLASS_NAME, "product_pod")
# Take a photo of only that specific book box instead of the whole page
located_element.screenshot(element_full_path)
print("The target element has been successfully captured and saved!")

# Close the browser and end the automated session
driver.quit()
print("The demonstration for automated screen captures has been successfully concluded!")
