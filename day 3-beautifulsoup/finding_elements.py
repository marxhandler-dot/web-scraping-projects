from bs4 import BeautifulSoup

html_doc = """
<html>
<body>
    <h1 class="title">Main Title</h1>
    <h2 class="subtitle">Subtitle</h2>
    <div class="content">
        <p>Paragraph 1</p>
        <p>Paragraph 2</p>
        <p>Paragraph 3</p>
    </div>
    <div class="sidebar">
        <a href="https://example.com">Link 1</a>
        <a href="https://google.com">Link 2</a>
    </div>
</body>
</html>
"""

soup = BeautifulSoup(html_doc, 'lxml')

# Find by tag
print("--- Find first h1 ---")
h1 = soup.find('h1')
print(h1.text)

# Find by class
print("\n--- Find by class ---")
title = soup.find(class_='title')
print(title.text)

# Find all paragraphs
print("\n--- Find all paragraphs ---")
paragraphs = soup.find_all('p')
for i, p in enumerate(paragraphs, 1):
    print(f"Paragraph {i}: {p.text}")

# Find all links
print("\n--- Find all links ---")
links = soup.find_all('a')
for link in links:
    print(f"Text: {link.text}")
    print(f"URL: {link['href']}")
    print()

#Find subtitle
print("\n--- Find Subtitle ---")
h2 = soup.find('h2')
print(h2.text)

#Find all content
print("\n--- Find All Content Divs ---")
content_divs = soup.find_all('div', class_= 'content')
count = len(content_divs)
print(f"Found {count} content div(s)")

#Paragraph inside content Div
print("\n--- Paragraphs Inside Content Div ---")
content_div = content_divs[0]
paragraphs_in_content = content_div.find_all('p')

for i, p in enumerate(paragraphs_in_content, 1):
    print(f"Content {i}: {p.text}")

# Challenge 2: Extract sidebar links
print("\n--- Links in Sidebar ---")
# Find all anchor tags (<a>) in the document
sidebar = soup.find('div', class_ = 'sidebar')
links = sidebar.find_all('a')
print("Extracted Links:")
# Iterate over the list of link tags
for link in links:
    text = link.get_text()
    url = link.get('href')
    print(f"Text: {text}")
    print(f"  URL: {url}")
    # Check if 'google' is in the URL
    if 'google' in url:
        print(f"Contains 'google': Yes")

    else:
        print(f"Contains 'google': No")

