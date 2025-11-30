import requests
from bs4 import BeautifulSoup
import time

def scrape_page(url):
    """Scrape books from a single page"""
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'lxml')

    books_data = []
    books = soup.find_all('article', class_='product_pod')

    for book in books:
        title = book.find('h3').find('a')['title']
        price = book.find('p', class_='price_color').text

        books_data.append({
            'title': title,
            'price': price
            })
    next_button = soup.find('li', class_='next')
    if next_button:
        next_page = next_button.find('a')['href']
    else:
        next_page = None

    return books_data, next_page

base_url = "http://books.toscrape.com/"
current_url = base_url
all_books = []
page_num = 1

while current_url:
    print(f"Scraping page {page_num}...")

    books, next_page = scrape_page(current_url)
    all_books.extend(books)

    if next_page:
        if not next_page.startswith('catalogue/'):
            next_page = 'catalogue/' + next_page
        current_url = base_url + next_page
        page_num += 1
        time.sleep(1)

    else:
        current_url = None

print(f"\n✅ Scraped {len(all_books)} total books from {page_num} pages!")
    
print(f"\nFirst 3 books:")
for i, book in enumerate(all_books[:3], 1):
    print(f"{i}, {book['title']} - {book['price']}")