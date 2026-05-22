# Import the json library
# This allows Python to save and read data in JSON format
import json

# Import requests to fetch webpage content
import requests

# Import BeautifulSoup to parse the HTML of the webpage
from bs4 import BeautifulSoup

# Import datetime so we can timestamp when the data was scraped
from datetime import datetime


# Website we want to scrape
url = ("https://books.toscrape.com/")

# Headers make the request appear like it is coming from a browser
my_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


# Send a request to the website
response = requests.get(url, headers=my_headers)

# Set encoding to UTF-8 to avoid character issues
response.encoding = "utf-8"

# Store the HTML content of the page
data = response.text

# Parse the HTML using BeautifulSoup
soup = BeautifulSoup(data, 'lxml')


# Select all book containers
books = soup.select("article.product_pod")

# Create an empty list to store book data
book_lists = []


# Loop through each book found
for book in books:

    # Create a dictionary containing information about the book
    result = {

        # Extract the book title
        "title": book.select_one('h3 a')['title'],

        # Extract the price text
        "price": book.select_one('div.product_price > p.price_color').text.strip(),

        # Extract availability status
        "availability": book.select_one('div.product_price > p.instock.availability').text.strip(),

        # Save the date and time when scraping occurred
        # strftime formats the date into a readable string
        "scraped_data": datetime.now().strftime("%m/%d/%y %I:%M %p")
    }

    # Add the dictionary to our list of books
    book_lists.append(result)

# Open (or create) a JSON file to save the data
with open("books.json", "w", encoding="utf-8") as file:

    # Write the book list into the JSON file
    # indent=2 makes the file easier to read
    json.dump(book_lists, file, indent=2)

# Print confirmation that the JSON file was saved
print(f"books.json has been saved successfully.")


# Try reading the JSON file to confirm it exists
try:

    # Open the JSON file in read mode
    with open("books.json", "r", encoding="utf-8") as file:

        # Load the data from the file
        json.load(file)

        # Print how many books were scraped
        print(f"Total number of books found: {len(book_lists)}")

# If the file does not exist, this error will be caught
except FileNotFoundError:
    print("No previous saved tasks found.")