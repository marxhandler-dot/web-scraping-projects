import csv

# Import datetime so we can generate timestamps for files and reports
from datetime import datetime

# Import the email sending function from another script
from email_alerts import mail_alerts

# dotenv allows us to load secret variables from a .env file
# This prevents hardcoding passwords or emails in the script
from dotenv import load_dotenv

import os

# Load environment variables from the .env file
load_dotenv()

# Retrieve the recipient email address stored in the environment file
receiver_email = os.getenv("recipient_email")


# Main function that checks for book deals
# filename = CSV dataset
# price_threshold = maximum price considered a "deal"
def deal_checker(filename= "scraped_books.csv",price_threshold=35):

    # Open the CSV file containing scraped book data
    with open(filename, "r", encoding="utf-8") as file:

        # Read each row as a dictionary
        reader = csv.DictReader(file)

        # Convert all rows into a list for easier processing
        all_books = list(reader)

        # Convert text values into proper numbers for comparison
        for books in all_books:
            books['price'] = float(books['price'])
            books['rating'] = int(books['rating'])

        # Filter books that qualify as "best deals"
        # Conditions:
        # - price is below the threshold
        # - rating is 4 stars or higher
        best_deal = [book for book in all_books if book['price'] < price_threshold and book['rating'] >= 4]


        # If deals are found, generate report and send email
        if best_deal:

            # Create a filename containing today's date
            formatted_date = f"deal_alerts_{datetime.now().strftime("%Y%m%d")}.txt"

            # Save deal information into a text report
            with open(formatted_date, 'w', encoding='utf-8') as file:

                file.write("BOOK DEAL ALERT!\n")

                # Write report creation timestamp
                file.write(f"Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n")

                # Write total number of deals found
                file.write(f"Total deals found: {len(best_deal)}\n")

                # Visual separator line
                file.write("-" * 30 + "\n")

                # Sort deals by price from lowest to highest
                sorted_deals = sorted(best_deal, key=lambda book:book['price'])

                # Write each deal to the report file
                for sort in sorted_deals:

                    file.write(f"Book Title: {sort['title']}\n")
                    file.write(f"Book Price: {sort['price']:.2f}\n")

                    # Convert rating number into star symbols
                    file.write(f"Book Rating: {'★' * sort['rating']}\n")

                    file.write(f"Book Availability: {sort['availability']}\n")

                    file.write("=" * 30 + "\n")


            # Prepare message content for the email alert
            messages = []

            # Format each deal into readable text
            for deal in best_deal:

                line = f"Book Title: {deal['title']}\n Book Price: {deal['price']:.2f}\n Book Rating: {'★' * deal['rating']}\n Book Availability: {deal['availability']}\n"

                messages.append(line)

            # Join all deal messages together into one email body
            final_message = "\n".join(messages)

            # Send the email alert using the email function
            mail_alerts(receiver_email, "Best Deal Books Result", final_message)

            # Print confirmation messages in the terminal
            print(f"Number of books found with good deals: {len(best_deal)}")
            print(f"File name: {formatted_date} was created and saved successfully!")

            return True

        else:
            # If no deals are found
            print("Sorry No Deals where found!")
            return False


# This block ensures the function runs only when the script
# is executed directly (not when imported as a module)
if __name__ == "__main__":
    deal_checker(price_threshold=35)