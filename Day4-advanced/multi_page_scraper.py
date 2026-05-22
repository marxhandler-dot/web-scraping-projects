# Import 'requests' to visit sites, 'BeautifulSoup' to read them, 
# 'time' to add pauses, and 'urljoin' to glue web addresses together.
import requests
from bs4 import BeautifulSoup
import time
from urllib.parse import urljoin

# This is a "Function"—a saved set of instructions we can reuse.
# It visits a page, grabs book info, and looks for a "Next" button.
def scrape_page(url = ("https://books.toscrape.com/")):
    # Identify ourselves as a standard web browser
    my_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    
    # Visit the page and ensure it reads special characters correctly
    response = requests.get(url, headers=my_headers)
    response.encoding = "utf-8"
    
    # Turn the page code into a searchable 'soup' object
    data = response.text
    soup = BeautifulSoup(data, "lxml")
    
    # Find all book containers on the page
    books = soup.select("article.product_pod")
    items = [] # Create an empty folder to store our results
    
    # Loop through every book found on this specific page
    for book in books:
        # Create a dictionary (a mini-file) with Title, Price, and Rating
        result = {
            "title": book.select_one('h3 a')['title'], 
            "price": book.select_one('div.product_price > p.price_color').text, 
            "rating": book.select_one('p.star-rating')['class'][1]
        }
        # Add this book's info to our 'items' folder
        items.append(result)
    
    # Look for the "Next" button link
    href = soup.select_one('li.next a')
    
    # If a "Next" button exists, send back the books AND the link to the next page
    if href is not None:
        return items, href['href']
    else:
        # If there's no Next button, send back the books and 'None' (nothing)
        return items, None
        

# --- THE MAIN PROGRAM STARTS HERE ---

# Set the starting address
base_url = ("https://books.toscrape.com/") #This get's called 1st.

# Run the function for the first time to get the first set of books and the first 'next' link
items, href = scrape_page() # This unpacks the items and href while calling the function at the same time.

# Start a loop that keeps running as long as it finds a "Next" button
while True:
    if href is not None: # Then the program goes inside the loop to check for the next page.
        # Wait half a second so we don't overwhelm the website's server
        time.sleep(0.5) # This pauses the page for .5 seconds for "politeness delay".
        
        # Combine the main website address with the "next" link (e.g., page-2.html)
        # Using [urllib.parse.urljoin](https://docs.python.org) ensures the link is formatted correctly.
        combined_url = urljoin(base_url, href) 
        
        # Update our current location to this new page address
        base_url = combined_url 
        
        # Run the function again on the new page to get more books and the NEXT link
        new_items, href = scrape_page(base_url) 
        
        # Add the newly found books into our master list
        items.extend(new_items) 
    else:
        # If the function returns 'None' for the link, we stop the loop
        print("You have reached the last page.")
        break

# Show the final total count of books collected across all pages
print(f"Number of Scrapped Books: {len(items)}") # Prints the length of the entire list.
