import requests
from bs4 import BeautifulSoup

#List of scraper-friendly websites

test_sites = [("Books to Scrape", "http://books.toscrape.com/"),
    ("Quotes (HTTP)", "http://quotes.toscrape.com/"),
    ("Scrapethissite", "https://www.scrapethissite.com/pages/simple/"),
    ("Example.com", "http://example.com/"),
    ("HTTPBin", "http://httpbin.org/html"),]

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

print("🔍 Testing which websites are accessible...\n")
print("=" * 60)

working_sites = []

for name, url in test_sites:
    try:
        response = requests.get(url, headers = headers, timeout = 10)

        if response.status_code == 200:
            print(f"✅ {name}")
            print(f"   URL: {url}")
            print(f"   Status: {response.status_code}")
            print(f"   Size: {len(response.content)} bytes")
            working_sites.append((name, url))

        else:
            print(f"⚠️  {name} - Status: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"❌ {name} - BLOCKED")
        print(f"   Error: {str(e)[:80]}...")
    
    print("-" * 60)

print(f"\n🎉 Summary: {len(working_sites)} out of {len(test_sites)} sites accessible!\n")

if working_sites:
    print("✅ You can practice with these sites:")
    for name, url in working_sites:
        print(f"   • {name}: {url}")
else:
    print("⚠️  No sites accessible. We'll use offline scraping!")