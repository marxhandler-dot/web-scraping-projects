# Import the 'BeautifulSoup' tool to read HTML and the 'requests' tool to visit websites
from bs4 import BeautifulSoup
import requests

# Save the web address of the bookstore we want to visit into a variable
url = ("https://books.toscrape.com/")

# Create a "User-Agent" which tells the website we are using a standard web browser (like Chrome)
my_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

# Use the requests tool to visit the site; 'verify=False' tells it not to worry about security certificates
response = requests.get(url, headers=my_headers, verify=False)

# Take the raw HTML code from the website's response and save it as 'data'
data = response.text

# Turn that raw code into a "Soup" object that Python can easily search through
soup = BeautifulSoup(data, "lxml")

# Find every container on the page that has the class "product_pod" (these are the book boxes)
items = soup.find_all(class_="product_pod")

# Loop through the list of books found, keeping track of the count (starting at 1)
for index, item in enumerate(items, start=1):
    # This long line does three things:
    # 1. Finds the 'h3' title, looks inside for the link, and grabs the full 'title' text
    # 2. Finds the element with the class 'price_color' to get the cost
    # 3. Finds the 'p' tag for star ratings and grabs the second descriptive class (like "Three" or "Four")
    # Finally, it prints all this info in a clean, numbered list format
    print(f"{index}. Book Title: {item.find("h3").find("a")["title"].strip()} | Book Price: {item.find(class_="price_color").text.strip()} | Star Rating: {item.find("p", class_="star-rating")["class"][1]}")
