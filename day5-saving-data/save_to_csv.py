import csv
import requests
from bs4 import BeautifulSoup

#Scraping code
url = "https://books.toscrape.com"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

#Collect data in a list
scraped_data = []
books = soup.find_all('article', class_='product_pod')

for book in books:
    name = book.find('h3').find('a')['title']
    price = book.find('p', class_='price_color').text.strip()
    scraped_data.append({'name': name, 'price': price})

#Save the CSV using built-in csv module
with open('books.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=['name', 'price'])
    writer.writeheader()
    writer.writerows(scraped_data)

print("Data saved to books.csv")