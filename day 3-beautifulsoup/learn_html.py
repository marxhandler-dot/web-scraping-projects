from bs4 import BeautifulSoup

# Sample HTML
html_doc = """
<html>
<head><title>My First Scrape</title></head>
<body>
    <h1 class="main-heading">Welcome to Web Scraping</h1>
    <p class="intro">This is a paragraph.</p>
    <div id="content">
        <p>First content paragraph</p>
        <p>Second content paragraph</p>
    </div>
    <ul>
        <li>Item 1</li>
        <li>Item 2</li>
        <li>Item 3</li>
    </ul>
</body>
</html>
"""

# Parse the HTML
soup = BeautifulSoup(html_doc, 'lxml')

# Print formatted HTML
print("=== Pretty Printed HTML ===")
print(soup.prettify())

print("\n=== Extract Title ===")
print(soup.title.string)

print("\n=== Extract H1 ===")
print(soup.h1.string)

print("\n=== Extract All Paragraphs ===")
paragraphs = soup.find_all('p')
for i, p in enumerate(paragraphs, 1):
    print(f"Paragraph {i}: {p.string}")

print("\n=== Extract List Items ===")
list_items = soup.find_all('li')
for item in list_items:
    print(f"- {item.string}")