# Import the 'BeautifulSoup' tool, which helps Python read and understand website code (HTML)
from bs4 import BeautifulSoup

# This is a string of text containing a sample webpage's HTML code
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Advanced Sample Page</title>
</head>
<body>
    <!-- Multiple classes: 'main-title' and 'text-center' -->
    <h1 class="main-title text-center">Welcome to Python Parsing</h1>
    
    <!-- Section 1: Intro -->
    <div class="section-container" id="intro-section">
        <p class="description primary-text">This is the first paragraph with two classes.</p>
        <p class="description secondary-text">This is the second paragraph; it shares one class but has a unique second one.</p>
        <a href="https://www.google.com" class="link external-link">Click here to search</a>
    </div>

    <!-- Section 2: Data Content -->
    <div class="section-container" id="content-container">
        <h2 class="subtitle">Feature List</h2>
        <p class="highlight warning">Note: This content is inside a different div with its own ID.</p>
        
        <ul class="item-list custom-style">
            <li class="list-item odd">First item <span class="badge">New</span></li>
            <li class="list-item even">Second item</li>
            <li class="list-item odd">Third item <span class="badge">Updated</span></li>
            <li class="list-item even">Fourth item</li>
        </ul>
    </div>

    <!-- Footer Area -->
    <footer class="footer-area muted-text">
        <p>&copy; 2023 Python Web Scraper Documentation</p>
    </footer>
</body>
</html>
"""

# Turn the raw text above into a "Soup" object that Python can search through
# "lxml" is a fast engine that helps break down the HTML structure
soup = BeautifulSoup(html_content, "lxml")

# Find and print the very first <h1> (Heading 1) it encounters on the page
print(soup.find("h1"))

# Find the first paragraph that has exactly these two styling classes
print(soup.find(class_ = "description primary-text"))

# Collect ALL paragraph tags (<p>) and put them into a list called 'items'
items = soup.find_all("p")

# Go through each paragraph found, clean up extra spaces, and print just the text
for item in items:
    print(item.text.strip())

# Collect ALL clickable links (<a> tags) on the page
links = soup.find_all('a')

# Go through each link and print its 'href' value (the actual web address it points to)
for link in links:
    print(link['href'].strip())
