import requests  # Import the library that allows Python to talk to the internet

# We use a try block to 'test' code that might fail (like internet connection issues)
try:
    # The web address (endpoint) for the API that provides random quotes
    url = (f"https://zenquotes.io/api/random")
    
    # Headers tell the website a bit about who is visiting; it helps prevent being blocked
    my_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    # Actually send the request to the website
    response = requests.get(url, headers=my_headers)
    
    # This line checks if the website sent back an error (like a 404 or 500)
    # If there's an error, it "raises" it so the 'except' blocks below can catch it
    response.raise_for_status()

# This block runs ONLY if the website takes too long to respond
except requests.exceptions.Timeout:
    print("The request timed out!")

# This block runs ONLY if the website exists but returns a specific error (like "Page Not Found")
except requests.exceptions.HTTPError:
    print("HTTP error occured")

# The 'else' block runs ONLY if the 'try' block was successful (no errors occurred)
else:
    # Convert the raw data from the website into a Python list/dictionary
    # ZenQuotes returns a list, so we access the first item using [0]
    result = response.json()
    
    # Open 'quotes.txt' in 'a' (append) mode. 
    # 'a' adds to the end of the file instead of overwriting what is already there.
    with open("quotes.txt", "a", encoding="utf-8") as f:
        # result[0]['q'] is the Quote text; result[0]['a'] is the Author
        f.write(f"Quote: {result[0]['q']} - Written by: {result[0]['a']}\n")
    
    # Print the quote to the console so the user can see it immediately
    print(f"Quote: {result[0]['q']} — Written by: {result[0]['a']}")
    print("Text file saved successfully!")
