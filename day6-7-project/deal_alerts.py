from analyze_prices import load_books_and_convert_numbers, find_deals
from datetime import datetime
import operator
import os

def generate_deal_alert_report(csv_filename = "books_prices.csv", price_threshold=30.00, min_stars=4):
    """
    Generates a deal alert report by finding books below a given price threshold
    and above a minimum star rating.
    
    The report is saved to a uniquely named text file in a 'reports' directory.

    Args:
        csv_filename (str): The name of the input CSV file.
        price_threshold (float): The maximum price for a book to be considered a deal.
        min_stars (int): The minimum star rating required for a deal.
    """
    #Load books (handles errors internally and returns [] if file is missing)
    books = load_books_and_convert_numbers(csv_filename)

    if not books:
        print("Cannot generate report due to no book data.")
        return
    
    #Finds the deals (price < $30, stars >= 4)
    deals = []
    for book in books:
        #Basic validation for clean data
        if isinstance(book.get('price'), (int, float)) and isinstance(book.get('stars'), int):
            if book['price'] < price_threshold and book ['stars'] >= min_stars:
                deals.append(book)

    #Sort deals by price for better presentation
    deals.sort(key=operator.itemgetter('price'))

    #Create filename with today's date
    today_str = datetime.now().strftime("%Y-%m-%d")
    report_filename = f"deal_report_{today_str}.txt"
    report_directory = 'reports'

    full_path = os.path.join(report_directory, report_filename)

    #Create reports directory if it doesn't exist
    if not os.path.exists(report_directory):
        os.makedirs(report_directory)

    #Write the alert report to the file
    with open(full_path, mode='w', newline='', encoding='utf-8') as report_file:
        report_file.write(f"*** Daily Book Deal Alert Report ({today_str}) ***\n")
        report_file.write(f"Criteria: Max Price < $ {price_threshold:.2f}, Min Stars >= {min_stars}\n")
        report_file.write(f"Total books processed: {len(books)}\n")
        report_file.write(f"Total deals found: {len(deals)}\n\n")

        if deals:
            report_file.write("--- Deals List (Sorted lowest price first) ---\n")
            for rank, deal in enumerate(deals, 1):
                report_file.write(f"{rank:02d}, Title: '{deal['title']}' | Price: ${deal['price']:.2f} | Stars: {deal['stars']}\n")
        else:
            report_file.write("No exceptional deals were found today based on the criteria.\n")

    print("\n--- Report Generation Complete ---")
    print(f"Alert report successfully saved to: '{full_path}'")
    
if __name__ == "__main__":
    generate_deal_alert_report(price_threshold=20.00, min_stars=4)