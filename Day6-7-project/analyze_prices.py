import csv

# Function that performs the analysis of the scraped book data
# This function reads the CSV file created by the scraper
# and calculates useful statistics such as average price,
# best deals, and most expensive books.
def analyzer():

    # Open the CSV file that contains the scraped book data
    # "r" means read mode. encoding ensures special characters work properly.
    with open("scraped_books.csv", "r", encoding="utf-8") as file:

        # Create an empty list where all book records will be stored
        read_books = []

        # DictReader reads each row of the CSV file as a dictionary
        # Example row:
        # {"title": "...", "price": "...", "rating": "...", "availability": "..."}
        reader = csv.DictReader(file)

        # Loop through each row in the CSV file
        for row in reader:

            # Convert the price from text to a float (number with decimals)
            # This allows us to perform calculations like average price
            row['price'] = float(row['price'])

            # Convert rating from text to integer so it can be compared numerically
            row['rating'] = int(row['rating'])

            # Add the cleaned row to our list of books
            read_books.append(row)


    # Total number of books in the dataset
    total_books = len(read_books)

    # Create a list containing only the prices of all books
    # This uses list comprehension to quickly extract the price values
    prices = [reads['price'] for reads in read_books]

    # Calculate the average price of all books
    average_price = sum(prices)/len(read_books)

    # Find the highest priced book
    highest_price = max(prices)

    # Find the lowest priced book
    minimum_price = min(prices)


    # Messages used for formatting output sections
    best_deal_message = "BEST DEALS!"
    expensive_message = "MOST EXPENSIVE!"
    message = "PRICE ANALYSIS"


    # Print a title banner for the analysis section
    print("=" * len(message))
    print(message)
    print("=" * len(message))

    # Display general statistics about the dataset
    print(f"Total number of books: {total_books}")
    print(f"Average price of books: {average_price:.2f}")
    print(f"Highest book price: {highest_price}")
    print(f"Minimum book price: {minimum_price}")


    # Print section header for the best deals
    print("=" * len(best_deal_message))
    print(best_deal_message)
    print("=" * len(best_deal_message))

    # Print a formatted table header
    # <30 means left-align the text within 30 characters
    print(f"{'#':<3} | {'Title':<30} | {'Price':<8} | {'Rating'}")


    # Filter books that qualify as a "best deal"
    # Conditions:
    # 1. Price is lower than the average price
    # 2. Rating is at least 4 stars
    best_deal = [book for book in read_books if book['price'] < average_price and book['rating'] >= 4]

    # Sort those deals by price (lowest first) and keep only the top 10
    best_book_deal = sorted(best_deal, key=lambda book:book['price'])[:10]


    # Loop through the selected best deals and display them
    # enumerate gives a number for each book starting from 1
    for i, book in enumerate(best_book_deal, 1):

        # Print each book in a nicely aligned table format
        # book['title'][:30] limits the title to 30 characters
        print(f"{i:<3} | {book['title'][:30]:<30} | {book['price']:<8} | {book['rating']}")


    # Print section header for the most expensive books
    print("=" * len(expensive_message))
    print(expensive_message)
    print("=" * len(expensive_message))

    # Print table header for this section
    print(f"{'#':<3} | {'Title':<30} | {'Price':<8}")


    # Sort all books by price from highest to lowest
    # Then select the top 5 most expensive books
    highest_priced_book = sorted(read_books, key=lambda book:book['price'], reverse=True)[:5]


    # Display those most expensive books
    for i, book in enumerate(highest_priced_book, 1):

        # Print the formatted book information
        print(f"{i:<3} | {book['title'][:30]:<30} | {book['price']:<8}")


# This condition ensures the function runs only when the script
# is executed directly, not when it is imported into another program
if __name__ == "__main__":
    analyzer()