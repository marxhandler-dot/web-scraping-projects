import requests
from datetime import datetime
import os

def get_random_quote():
    #fetch a random inspirational quote
    url = "https://zenquotes.io/api/random"

    try:
        response =requests.get(url)
        if response.status_code == 200:
            quote_data = response.json()[0]
            return f'"{quote_data["q"]}" - {quote_data["a"]}'
        else:
            return None
        
    except requests.exceptions.RequestException:
        return None

def save_quote_to_file(quote, filename='d:/PYCPRO1/web-scraping-projects/day 2 - apis/daily_quotes.txt'):
    #save quote with timestamp to specific location
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {quote}\n")

# Fetch and save quotes
print("=== Daily Motivation Fetcher ===\n")

num_quotes = 5
successful = 0

for i in range(num_quotes):
    quote = get_random_quote()
    if quote:
        print(f"✓ Quote {i+1}:")
        print(f"  {quote}\n")
        save_quote_to_file(quote)
        successful += 1
    else:
        print(f"✗ Quote {i+1}: Failed to fetch\n")

print(f"✅ Saved {successful}/{num_quotes} quotes to daily_quotes.txt")
