# Import the 'requests' library to help the code talk to websites
import requests
# Import 'BeautifulSoup' to help the code read and understand website HTML code
from bs4 import BeautifulSoup

# The specific web address (URL) we want to visit
url = ("https://books.toscrape.com/")
# A 'User-Agent' tells the website we are using a standard web browser (like Chrome)
my_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

# Send a request to the website to get its content using our browser "disguise"
# [Source: Python Requests Documentation](https://requests.readthedocs.io)
response = requests.get(url, headers=my_headers)
# Ensure the text is read correctly using 'utf-8' (a standard text format)
response.encoding = 'utf-8'

# Save the raw website code (the HTML) into a variable called 'data'
data = response.text

# Turn that raw code into a "Soup" object that we can easily search through
# [Source: BeautifulSoup Documentation](https://www.crummy.com)
soup = BeautifulSoup(data, "lxml")

# Find the very first book item on the page (represented by 'article.product_pod')
elements = soup.select_one("article.product_pod")
# Find and print the name of the "container" (parent) that holds this book
print(elements.parent.name)

# Look at everything inside that same container (the "children")
for child in elements.parent.children:
    # If the item is a valid part of the code (not just empty space), print its name
    if child.name:
        print(child.name)

# Find the next section of the website that sits right next to our current container
next_element = elements.parent.find_next_sibling()
# Print the raw code of that next section
print(next_element)
# Find the first link (the 'a' tag) in that new section and print its web address (the 'href')
print(next_element.select_one('a')['href'])

