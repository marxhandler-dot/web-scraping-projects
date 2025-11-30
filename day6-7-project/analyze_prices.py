import csv
import operator

def load_books_and_convert_numbers(filename):
    """
    Reads book data, converts 'price' to float and 'stars' to int, 
    and returns a list of dictionaries
    """

    books = []

    #Ensure correct handling of file reading
    try:
        with open(filename, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)

            # Iterate through the reader and append each dictionary (row) to the list
            for row in reader:
                # Create a NEW dictionary to store converted values
                processed_row = row.copy()

                #--- Convert price to a float
                if 'price' in processed_row and processed_row['price']:
                    try:
                        processed_row['price'] = float(processed_row['price'])
                    except ValueError:
                        print(f"Warning: Could not convert price '{processed_row['price']}' to float or book '{processed_row.get('title', 'N/A')}'.")
                
                # --- Convert stars to an integer (if a 'stars' column exists) ---
                if 'stars' in processed_row and processed_row['stars']:
                    try:
                        processed_row['stars'] = int(processed_row['stars'])
                    except ValueError:
                         # Handle cases where stars might be '4.5' (float) or non-numeric text
                         print(f"Warning: Could not convert stars '{processed_row['stars']}' to integer for book '{processed_row.get('title', 'N/A')}'.")

                books.append(processed_row)

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found")
        return []
    except Exception as e:
        print(f"An error occured: {e}")
        return[]
    
    #Print the result
    print(f"Successfully loaded and processed {len(books)} books")
    return books

def analyze_books(books):
    """
    Calculate statistics on book prices from a list of book dictionaries.
    Assumes 'price' fields are already numeric (floats/ints).
    """
    #Ensure we have books to analyze
    if not books:
        print("No books provided for analysis.")
        return
    
    #1. Total number of books
    total_books = len(books)

    #Prepare for calculations
    total_price_sum = 0
    most_expensive = None
    cheapest = None

    for book in books:
        # We wrap this in a try/except in case a price conversion was missed earlier
        try:
             current_price = book['price']

        except (KeyError, TypeError):
            print(f"Skipping book due to missing or invalid price data {book.get('title', 'N/A')}")
            continue

        total_price_sum += current_price

        # Initialize most_expensive and cheapest with the first valid book
        if most_expensive is None or current_price > most_expensive['price']:
            most_expensive = book

        if cheapest is None or current_price < cheapest['price']:
            cheapest = book

    # 2. Average price
    # Check total_books again just in case all books were skipped by the try/except
    if total_books > 0:
        average_price = total_price_sum / total_books
    else:
        average_price = 0.0

    # 3. and 4. Results were found in the loop

    #--- Print the results ---
    print("\n--- Book Price Analysis ---")
    print(f"Total number of books: {total_books}")
    print(f"Average price: ${average_price:.2f}")
    
    if most_expensive:
        print(f"Most expensive book: '{most_expensive['title']}' (${most_expensive['price']:.2f})")
    if cheapest:
        print(f"Cheapest book: '{cheapest['title']}' (${cheapest['price']:.2f})")         

def analyze_books_get_average(books):
    """Helper function to calculate the average price."""
    if not books:
        return 0
    total_sum = sum(book['price'] for book in books if isinstance(book.get('price'), (int, float)))
    valid_books_count = len([b for b in books if isinstance(b.get('price'), (int, float))])
    return total_sum / valid_books_count if valid_books_count else 0.0

def find_deals(books, price_threshold=None, min_stars=4):
    """
    Find books that are good deals:
    - Below average price (or custom threshold)
    - Have minimum star rating
    """

    # 1. If price_threshold is None, calculate the average price
    if price_threshold is None:
        average_price = analyze_books_get_average(books)
        price_threshold = average_price
        print(f"\n--- Finding Deals ---")
        print(f"Using custom price threshold: ${price_threshold:.2f}")

    # 2. Filter books where: price < threshold AND stars >= min_stars
    deals_found = []

    for book in books:
        # Basic validation that price and stars are numeric types
        if not isinstance(book.get('price'), (int, float)) or not isinstance(book.get('stars'), (int, float)):
            continue

        if book['price'] < price_threshold and book['stars'] >= min_stars:
            deals_found.append(book)

    # 3. Print how many deals were found
    print(f"Total deals found matching criteria (price < ${price_threshold:.2f} and stars >= {min_stars}): {len(deals_found)}")

    # 4. Print the top 10 deals (sorted by price, lowest first)
    if deals_found:
        # Sort deals by price using the operator module for clean sorting
        deals_found.sort(key=operator.itemgetter('price'))

        print("\n--- Top 10 Best Deals (Sorted by lowest price) ---")
        # Use slicing [0:10] to get only the top 10 results
        for rank, deal in enumerate(deals_found[:10], 1):
            print(f"{rank}. '{deal['title']}' ${deal['price']:.2f} ({deal['stars']} stars)")
        else:
            print("No deals found to display")

if __name__ == "__main__":
    # Example CSV content for 'books_prices_stars.csv':
    # title,author,price,stars
    # The Hitchhiker's Guide to the Galaxy,Douglas Adams,10.50,5
    # Pride and Prejudice,Jane Austen,8.99,4
    # Non-Numeric Price Example,Test Author,Free,1

    books_list = load_books_and_convert_numbers('books_prices.csv')
    analyze_books(books_list)
    find_deals(books_list)

    #Verify the types have changed
    if books_list:
        print("\nType check for the first book:")
        first_book = books_list[0]
        print(f"Price type: {type(first_book['price'])}, Value: {first_book['price']}")
        if 'stars' in first_book:
            print(f"Stars type: {type(first_book['stars'])}, Value: {first_book['stars']}")