# We start by importing the 'BeautifulSoup' tool from the 'bs4' library.
# Think of this as opening a specialized toolkit designed to read and understand web pages.
from bs4 import BeautifulSoup

# This is a multi-line string variable named 'html_content'.
# We use triple quotes (""") to tell Python that all the text inside—including 
# the line breaks and spaces—should be treated as one long piece of HTML document.
html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Sample Page</title>
</head>
<body>
    <h1 class="main-title">Welcome to Python Parsing</h1>
    
    <p class="description">This is a simple paragraph for testing.</p>
    <p class="highlight">This paragraph has a different class.</p>
    
    <div id="content-container">
        <p>Inside the div, we have a list:</p>
        <ul>
            <li>First item</li>
            <li>Second item</li>
            <li>Third item</li>
        </ul>
    </div>
</body>
</html>
"""

# Here, we create our "soup" object. We pass two things to the BeautifulSoup class:
# 1. 'html_content': The raw text we want to analyze.
# 2. "lxml": The 'engine' or parser we want to use to break the text apart.
# Once this line runs, the computer no longer sees "just text"; it understands 
# which parts are headers, which are paragraphs, and how they relate to each other.
soup = BeautifulSoup(html_content, "lxml")

# 'prettify()' is a built-in helper. Often, raw HTML is messy or has weird spacing.
# This function organizes the HTML into a clean, "pretty" format with consistent 
# indentations, making it much easier for a human to read when printed.
result = soup.prettify()

# Finally, we display the "prettified" version of our document to the screen.
print(result)
