# Import the requests library
# This library allows Python to send HTTP requests to websites
import requests

# Import BeautifulSoup from bs4
# BeautifulSoup helps us parse (read and navigate) HTML code from a webpage
from bs4 import BeautifulSoup

# Import datetime so we can record when the data was scraped
from datetime import datetime

# Import csv so we can save the scraped data into a CSV file
import csv

# The website we want to scrape
# This site is designed for practicing web scraping
url = ("https://books.toscrape.com/")

# Headers help make our request look like it came from a real browser
# Some websites block requests that look like bots
my_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

# Send a request to the website
response = requests.get(url, headers=my_headers)

# Ensure the response text is interpreted using UTF-8 encoding
# This prevents issues with special characters
response.encoding = "utf-8"

# Store the raw HTML content from the webpage
data = response.text

# Parse the HTML using BeautifulSoup and the lxml parser
# This allows us to search through the webpage structure easily
soup = BeautifulSoup(data, 'lxml')

# Select all book containers from the page
# Each book on the site is inside an <article class="product_pod">
books = soup.select("article.product_pod")

# Create an empty list to store all scraped book data
book_lists = []

# Loop through each book found on the page
for book in books:

    # Create a dictionary to store information about a single book
    result = {

        # Extract the book title from the <a> tag inside <h3>
        # The title is stored inside the 'title' attribute
        "title": book.select_one('h3 a')['title'],

        # Extract the price text and remove extra whitespace
        "price": book.select_one('div.product_price > p.price_color').text.strip(),

        # Extract availability text (like "In stock")
        "availability": book.select_one('div.product_price > p.instock.availability').text.strip(),

        # Record the exact date and time when the data was scraped
        "scraped_data": datetime.now()
    }

    # Add the dictionary to our book list
    book_lists.append(result)


# Open (or create) a CSV file named "books.csv"
# 'w' means write mode (overwrite the file if it already exists)
with open('books.csv', 'w', encoding='utf-8') as file:

    # Create a CSV writer that uses dictionary keys as column headers
    writer = csv.DictWriter(file, fieldnames = ["title", "price", "availability", "scraped_data"])

    # Write the column headers to the CSV file
    writer.writeheader()

    # Write each book dictionary as a row in the CSV file
    writer.writerows(book_lists)

# Print a message to confirm the file was saved
print("Text file saved sucessfully")