# Import the JSON module so we can read data from a JSON file
# JSON is a common format used to store structured data (similar to a list of dictionaries)
# In this project, our scraped book data was saved earlier into a file called "books.json"
import json


# Try to open the books.json file
# The "try" block allows the program to attempt something that might fail
# If it fails, the program will jump to the "except" section instead of crashing
try:

    # Open the JSON file in read mode ("r")
    # encoding="utf-8" ensures characters like £ are read correctly
    with open("books.json", "r", encoding="utf-8") as file:

        # json.load() reads the JSON file and converts it into Python data
        # In this case, it becomes a list of dictionaries where each dictionary represents one book
        loaded_books = json.load(file)


# If the file doesn't exist, show an error message
# FileNotFoundError happens if "books.json" is missing
except FileNotFoundError:
    print("No previous saved tasks found!")

# Create a variable to store the total price of all books
# This will be used later to calculate the average price
total = 0

# Create a counter to track how many books are currently in stock
count = 0

# Create an empty list that will store titles of books that cost less than £20
low_titles = []


# Loop through each book in the loaded_books list
# Each item in loaded_books is a dictionary containing details about a book
for books in loaded_books:

    # Get the price value from the current book dictionary
    # Example value might look like: "£51.77"
    prices = books['price']

    # Remove the £ symbol from the price string using strip('£')
    # Then convert the remaining number into a float (decimal number)
    converted_prices = float(prices.strip('£'))

    # Add the numeric price to the total price variable
    # This helps us calculate the average later
    total += converted_prices

    # Get the availability status of the book
    # Example value might be "In stock"
    avail_books = books['availability']

    # Check if the book is currently in stock
    if avail_books == 'In stock':

        # If it is in stock, increase the counter by 1
        count += 1

    # Check if the book price is less than £20
    if converted_prices < 20.00:

        # If it is cheaper than £20, get the title of the book
        low = books['title']

        # Add the book title to the list of cheap books
        low_titles.append(low)


# Calculate the average price of all books
# Divide the total price by the total number of books
average_price = total/len(loaded_books)


# Print the calculated average price
# :.2f means show the number with exactly 2 decimal places
print(f"The average price of books: £{average_price:.2f}")

# Print how many books are currently in stock
print(f"Number of books currently in stock: {count}")

# Print how many books cost less than £20
print(f"The number of books with prices lower than £20 are: {len(low_titles)}")

# Print the titles of those cheaper books
print(f"The name books that are below £20 are: {low_titles}")