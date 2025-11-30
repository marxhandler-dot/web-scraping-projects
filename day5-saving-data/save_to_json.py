import requests
from bs4 import BeautifulSoup
import json # Import the JSON module
# --- Scraping Configuration ---
# The URL of the website we want to scrape. This site is a sandbox for web scraping practice.
url = "https://books.toscrape.com"

# --- Fetching the Web Page ---
# Send an HTTP GET request to the URL to retrieve the page content.
response = requests.get(url)

# Parse the HTML content of the page using BeautifulSoup. This makes it easy to search for specific elements.
soup = BeautifulSoup(response.content, 'html.parser')

# --- Data Collection ---
# Create an empty list to store the scraped data. We will add a dictionary for each book.
scraped_data = []

# Find all HTML 'article' tags that have the class 'product_pod'. Each of these tags represents one book listing.
books = soup.find_all('article', class_='product_pod')

# Loop through each book listing found
for book in books:
    # Inside each book element, find the <h3> tag, then the <a> tag within it, and get the 'title' attribute.
    # This attribute holds the full book title.
    name = book.find('h3').find('a')['title']

    # Find the <p> tag with the class 'price_color', get the text inside it, and remove any leading/trailing whitespace
    price = book.find('p', class_='price_color').text.strip()

    # Add the extracted name and price as a dictionary to our list.
    scraped_data.append({'name': name, 'price': price})

# --- Saving to a JSON File ---
file_name = 'books.json'
# We use the 'with open(...)' structure to ensure the file is automatically closed when we are done.
# 'books.json' is the name of the file to be created.
# 'w' mode means we are opening the file for writing.
# 'encoding="utf-8"' ensures proper handling of different character types.
with open(file_name, 'w', encoding='utf-8') as json_file:
     # Use json.dump() to write the Python list (scraped_data) to the file object (json_file).
    # indent=4 makes the JSON file human-readable with nice formatting and indentation.
    json.dump(scraped_data, json_file, indent=4)

# Print a message to the console to confirm the operation is complete.
print(f"Data successfully saved to {file_name}")

# --- Reading the JSON File Back and Reporting ---
print(f"\n--- Loading Data from {file_name} ---")

# Initialize an empty list to store the data once read back from the file.
loaded_books_list = []

# Open the file again, this time in read mode ('r').
with open(file_name, 'r', encoding='utf-8') as json_file:
    # Use json.load() to read the JSON content from the file and convert it into a Python list of dictionaries.
    loaded_books_list = json.load(json_file)

# Print the total number of items (books) that were loaded from the file.
print(f"Successfully loaded {len(loaded_books_list)} books.")

# Check if the list is not empty before trying to access elements.
if loaded_books_list:
    # Access the first item in the list (index 0).
    first_book = loaded_books_list[0]
    # Print the name and price of the first book using its dictionary keys.
    print(f"First book found: Name='{first_book['name']}', Price='{first_book['price']}'")

else:
    print("The loaded list is empty.")