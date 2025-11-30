import requests
from bs4 import BeautifulSoup
import time
from datetime import datetime
import csv

def get_price_number(price_text):
    """Convert '£51.77' to 51.77"""
    return float(price_text.replace('£', '').replace('Â', ''))

def scrape_page(url):
    """Scrape books from a single page"""
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'lxml')

    books_data = []
    books = soup.find_all('article', class_='product_pod')

    for book in books:
        title = book.find('h3').find('a')['title']
        price_text = book.find('p', class_='price_color').text
        price = get_price_number(price_text)


        rating_tag = book.find('p', class_='star-rating')
        rating = rating_tag['class'][1]

        rating_map = {'One':1, 'Two':2, 'Three':3, 'Four':4, 'Five':5}
        stars = rating_map.get(rating, 0)

        #Check availability
        availability = book.find('p', class_='instock availability').text.strip()

        books_data.append({
            'title': title,
            'price': price,
            'stars': stars,
            'availability': availability,
            'scraped_date': datetime.now().strftime('%Y-%m-%d %H:%M')
            })
        
    next_button = soup.find('li', class_='next')
    if next_button:
        next_page = next_button.find('a')['href']
    else:
        next_page = None

    return books_data, next_page

def save_to_csv(books, filename='books_prices.csv'):
    """Save books to CSV"""
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['title', 'price', 'stars', 'availability', 'scraped_date']
        writer =  csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(books)
        
    print(f"✅ Saved {len(books)} books to {filename}")

base_url = "http://books.toscrape.com/"
current_url = base_url
all_books = []
page_num = 1

while current_url:
    print(f"Scraping page {page_num}...")

    books, next_page = scrape_page(current_url)
    all_books.extend(books)

    # Stop after 3 pages for testing
    if page_num >= 3 and next_page:
        next_page = None

    if next_page:
        if not next_page.startswith('catalogue/'):
            next_page = 'catalogue/' + next_page
        current_url = base_url + next_page
        page_num += 1
        time.sleep(1)

    else:
        current_url = None

save_to_csv(all_books)

print(f"\n✅ Scraped {len(all_books)} total books from {page_num} pages!")
    
print(f"\nFirst 3 books:")
for i, book in enumerate(all_books[:3], 1):
    print(f"{i}, {book['title']} - {book['price']}")