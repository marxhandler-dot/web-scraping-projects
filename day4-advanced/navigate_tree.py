import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'lxml')

#Get first book
book = soup.find('article', class_='product_pod')

print("--- Parent ---")
print(f"Parent tag: {book.parent.name}")

print("\n--- Children ---")
for child in book.children:
    if child.name: #Skip text nodes
        print(f"Child: {child.name}")

print("\n--- Next Sibling (next book) ---")
next_book = book.find_next_sibling()
if next_book:
    next_title = next_book.find('h3').find('a')['title']
    print(f"Next book: {next_title}")

print("\n--- Find specific element inside book ---")
price = book.find('p', class_='price_color')
print(f"Price: {price.text}")


print("\n--- All Books (first 3) ---")
all_books = soup.find_all('article', class_='product_pod', limit=3)
for i, book in enumerate(all_books, 1):
    title = book.find('h3').find('a')['title']
    price = book.find('p', class_='price_color').text
    print(f"{i}. {title}")
    print(f" Price: {price}")