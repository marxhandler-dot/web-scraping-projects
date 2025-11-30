import requests
from bs4 import BeautifulSoup
import json
import re # Import the regular expression module for cleaning price strings

# Import the regular expression module for cleaning price strings
url = "https://books.toscrape.com"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')
scraped_data = []
books = soup.find_all('article', class_='product_pod')

for book in books:
    name = book.find('h3').find('a')['title']
    price_str = book.find('p', class_='price_color').text.strip()

    # Clean the price string: remove currency symbols (like '£') using regex
    # and convert the result to a floating-point number for mathematical calculations.
    price_float = float(re.sub(r'[^\d.]', '', price_str))

    scraped_data.append({'name': name, 'price': price_float})

# --- Saving to a JSON File ---
file_name = 'books_with_prices.json'
with open(file_name, 'w', encoding='utf-8') as json_file:
    json.dump(scraped_data, json_file, indent=4)

print(f"Data successfully saved to {file_name}\n")

# --- Analysis: Loading the data back to analyze it ---

print(f"=== Analyzing Data from {file_name} ---")

loaded_books_list = []
with open(file_name, 'r', encoding = 'utf-8') as json_file:
    loaded_books_list = json.load(json_file)

# --- Perform Calculations and Analysis ---

# 1. Total Number of Books
total_books = len(loaded_books_list)

# Initialize variables to keep track of min/max books and total price sum.
# We set initial min/max prices to extreme values to ensure the first book always replaces them.
# A small trick is to use the first book itself as the starting point.
if loaded_books_list:
    most_expensive = loaded_books_list[0]
    cheapest = loaded_books_list[0]
    total_price_sum = 0.0

    # Iterate through every book in our loaded list
    for book in loaded_books_list:
        current_price = book['price']
        total_price_sum += current_price

        # Check if the current book's price is higher than the current 'most_expensive'
        if current_price > most_expensive['price']:
            most_expensive = book

        # Check if the current book's price is lower than the current 'cheapest'
        if current_price < cheapest['price']:
            cheapest =  book

    average_price = total_price_sum / total_books

     # --- Print the Results ---
    print(f"Total number of books found: {total_books}")

    # We format prices to 2 decimal places for better readability
    print(f"Average book price: £{average_price:.2f}")
    print(f"Most expensive book: '{most_expensive['name']} (price: £{most_expensive['price']:.2f})")
    print(f"Cheapest book: '{cheapest['name']}' (Price: £{cheapest['price']:.2f})")

else:
    print("The list of books is empty, cannot perform analysis")