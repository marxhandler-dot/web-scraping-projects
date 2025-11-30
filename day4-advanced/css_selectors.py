import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'lxml')

print("--- Using CSS Selectors ---\n")

#Select all book containers
books = soup.select_one('.product_pod')
print(f"Found {len(books)} books using .product_pod")

#Select first book title
first_title = soup.select_one('.product_pod h3 a')
print(f"\nFirst book title: {first_title['title']}")

#Select all book prices
prices = soup.select('.price_color')
print(f'\nAll prices:')
for price in prices[:5]: #Just show first 5
    print(f" -{price.text}")

#select all star ratings
ratings = soup.select('.star-rating')
print(f"\nFound {len(ratings)} ratings")

#Complex selector - books that are in stock
in_stock = soup.select('.product_pod .instock')
print(f"\nBooks in stock: {len(in_stock)}")

#Find ALL books on the page
all_books = soup.select('article.product_pod')
print(f"\nUsing 'article.product_pod': {len(all_books)} books")

#Get the actual star rating class
first_rating = soup.select_one('.star-rating')
print(f"\nFirst book rating classes: {first_rating['class']}")

#Select book titles differently
titles = soup.select('h3 a')
print(f"\nFound {len(titles)} titles")
print(f" First 3 titles:")
for title in titles[:3]:
    print(f" -{title['title']}")