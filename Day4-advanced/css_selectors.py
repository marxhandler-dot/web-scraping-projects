# Import 'requests' to visit websites and 'BeautifulSoup' to read the website's code
import requests
from bs4 import BeautifulSoup

# Save the web address we want to visit into a variable named 'url'
url = ("https://books.toscrape.com/")

# Create a "User-Agent" to tell the website we are a human using a regular Windows computer
my_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

# Use 'requests' to go to the website and bring back the page information
response = requests.get(url, headers=my_headers)

# Make sure the computer understands special characters (like symbols) by using 'utf-8' encoding
# This is available via the [Requests Library Documentation](https://requests.readthedocs.io)
response.encoding = 'utf-8'

# Extract the raw HTML text from the website and store it in 'data'
data = response.text

# Turn that raw text into a "Soup" object so Python can search through it like a map
soup = BeautifulSoup(data, "lxml")

# Find every item with the CSS style ".product_pod" (the container for each book)
item = soup.select(".product_pod")

# Print out the total number of books found on this page
print(len(item))

# Look for just the very first book title link inside an 'article' tag
book = soup.select_one("article.product_pod h3 a")

# Print the text hidden inside the 'title' attribute of that link
print(f"Book Title: {book['title']}")

# Find all paragraphs that have the class "star-rating"
ratings = soup.select("p.star-rating")

# Loop through every rating found one by one
for rate in ratings:
    # Print the second word in the class list (e.g., "Three" from ["star-rating", "Three"])
    print(f"Star Rating: {rate['class'][1]}")

# Find prices specifically located inside a 'product_price' box
prices = soup.select("div.product_price > p.price_color")

# Loop through every price found and print the actual text (like £51.77)
for price in prices:
    print(f"Book prices: {price.text}")
