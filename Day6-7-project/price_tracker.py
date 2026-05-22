# Import the requests library
# This library allows Python to send requests to websites
# Think of it like a browser asking a website for its content
import requests

# Import BeautifulSoup from the bs4 package
# BeautifulSoup helps us read and navigate the HTML structure of a webpage
from bs4 import BeautifulSoup

# Import the csv module
# This allows Python to save structured data into CSV files (spreadsheet-style files)
import csv

# Import datetime so we can record when the data was scraped
from datetime import datetime

# Import time so we can pause between page requests
# This prevents sending too many requests too quickly to the website
import time

# Function: price_cleaner
# Purpose: Convert a price string like "£51.77" into a number like 51.77
# This makes it easier to analyze or calculate prices later
def price_cleaner(prices):

    # Remove the "£" symbol from the price string
    # Then convert the remaining number into a float (decimal number)
    converted_prices = float(prices.strip('£'))

    # Return the cleaned numeric price
    return converted_prices

# Function: scraped_data
# Purpose: Scrape book data from multiple pages of the website
# The parameter "total_pages" tells the function how many pages to scrape
def scraped_data(total_pages):

    # Base URL of the website we are scraping
    base_url = ("https://books.toscrape.com/")

    # Headers make our request appear like it came from a real browser
    # Some websites block requests that appear to come from automated scripts
    my_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    # Create an empty list that will store information about every scraped book
    scraped_books = []

    # This dictionary converts the word-based rating into a number
    # Example: "three" → 3 stars
    rating_map = {
            "one": 1,
            "two": 2,
            "three": 3,
            "four": 4,
            "five": 5
    }

    # Loop through each page number from 1 up to total_pages
    for page_num in range(1, total_pages+1):

        # Print a message showing which page is currently being scraped
        print(f"Page {page_num} is being scraped.")

        # Build the full URL for the page
        # Example:
        # https://books.toscrape.com/catalogue/page-1.html
        url = (f"{base_url}catalogue/page-{page_num}.html")

        # Send a request to the webpage
        response = requests.get(url, headers=my_headers)

        # Ensure the page text is read using UTF-8 encoding
        response.encoding = "utf-8"

        # Store the raw HTML of the webpage
        data = response.text

        # Parse the HTML using BeautifulSoup
        # The 'lxml' parser helps read the HTML efficiently
        soup = BeautifulSoup(data, 'lxml')

        # Select all book containers on the page
        # Each book on this website is stored inside an <article class="product_pod">
        books = soup.select("article.product_pod")


        # Loop through every book found on the page
        for book in books:

            # Extract the book title from the HTML
            # The title is stored inside the "title" attribute of the <a> tag
            title = book.select_one('h3 a')['title']

            # Extract the book price text
            price = book.select_one('div.product_price > p.price_color').text.strip()

            # Convert the price into a numeric value using the earlier function
            cleaned_price = price_cleaner(price)

            # Extract the rating word from the HTML class
            # Example: "Three", "Four", etc.
            rating_word = book.select_one('p.star-rating')['class'][1].lower()

            # Convert the rating word into a number using rating_map
            rating_num = rating_map.get(rating_word, 0)

            # Extract the book availability text
            # Example: "In stock"
            availability = book.select_one('div.product_price > p.instock.availability').text.strip()

            # Create a dictionary containing all collected information about the book
            book_info = {
                "title": title,
                "price": cleaned_price,
                "rating": rating_num,
                "availability": availability,

                # Record the exact date and time when the data was scraped
                "scraped_date": datetime.now().strftime("%m/%d/%y %I:%M %p")
            }

            # Add the book information to the list of scraped books
            scraped_books.append(book_info)


        # Pause the script for 0.5 seconds before scraping the next page
        # This is good practice to avoid overwhelming the website server
        time.sleep(0.5)

    # After all pages have been scraped, return the collected data
    return scraped_books

# Function: save_data
# Purpose: Save the scraped book data into a CSV file
def save_data(scraped_books, filename="scraped_books.csv"):

    # Open the file in write mode
    # If the file already exists, it will be overwritten
    with open(filename, 'w', encoding='utf-8') as file:

        # Create a CSV writer that uses dictionary keys as column headers
        writer = csv.DictWriter(file, fieldnames=["title", "price", "rating", "availability", "scraped_data"])

        # Write the header row (column names)
        writer.writeheader()

        # Write each book dictionary as a row in the CSV file
        writer.writerows(scraped_books)

    # Print the total number of books saved
    print(f"Total number of books saved: {len(scraped_books)}")



# This block runs only if the script is executed directly
# It prevents the code from running automatically if the file is imported into another script
if __name__ == "__main__":

    # Inform the user that scraping is starting
    print("Beginning scraping now...")

    # Call the scraping function and scrape 50 pages of books
    result = scraped_data(total_pages=50)

    # Save the scraped results into a CSV file
    save_data(result)

    # Print the total number of books scraped
    print(f"Total number of books scraped: {len(result)}")