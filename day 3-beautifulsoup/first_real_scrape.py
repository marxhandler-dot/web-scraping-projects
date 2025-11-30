import requests
from bs4 import BeautifulSoup

def scrape_books():
    """
    Scrape book information from books.toscrape.com
    """
    url = "http://books.toscrape.com/"
    print(f"🔍 Fetching website: {url}\n")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    # 1. Fetch the website
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        print(f"✅ Successfully connected! Status: {response.status_code}\n")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return
    
    # 2. Parse with BeautifulSoup
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # YOUR TURN! 
    # Find all books on the page
    # Hint: Each book is in an <article> tag with class="product_pod"
    books = soup.find_all('article', class_= 'product_pod') # <-- YOU FILL THIS (use find_all)
    
    print(f"📚 Found {len(books)} books on the page!\n")
    print("=" * 70)
    
    # YOUR TURN!
    # Loop through first 5 books and extract:
    # - Title (it's in <h3> -> <a> tag, use the 'title' attribute)
    # - Price (it's in <p class="price_color">)
    
    for i, book in enumerate(books[:5], 1):  # Just first 5 for now
        # Extract title
        title_tag = book.find('h3').find('a')# <-- YOU FILL THIS

        title = title_tag['title']
        
        # Extract price
        price = book.find('p', class_='price_color').text # <-- YOU FILL THIS

        rating_tag = book.find('p', class_='star-rating')
        rating = rating_tag['class'][1]

        rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
        stars = rating_map.get(rating, 0)
        
        print(f"Book {i}:")
        print(f"  Title: {title}")
        print(f"  Price: {price}")
        print(f" Rating: {'⭐' * stars} ({rating})")
        print("-" * 70)

if __name__ == "__main__":
    scrape_books()