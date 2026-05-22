# Import the 'requests' library, which acts as a bridge 
# between your computer and the internet.
import requests

# The 'try' block starts a "safety zone." We put code here that 
# might fail, so we can catch any problems before they crash the program.
try:
    # This is the "address" (URL) we want to visit. Note: this 
    # specific username likely doesn't exist, which will trigger an error.
    url = ("https://api.github.com/users/thispersondoesnotexist123456")
    
    # We ask the website for data. We set a 'timeout' of 1 second, 
    # meaning if the site takes longer than 1 second to respond, we give up.
    response = requests.get(url, timeout = 1)
    
    # This line checks if the website gave a "Success" signal (like a 200 OK). 
    # If the page wasn't found (404) or there was a server error (500), it triggers an alarm.
    response.raise_for_status()

# This is a specific "safety net" that catches the error if 
# the website was too slow to respond (exceeding our 1-second limit).
except requests.exceptions.Timeout:
    print("The request timed out")

# This "safety net" catches errors related to the website itself, 
# like the page not existing or the server being down.
except requests.exceptions.HTTPError:
    print("HTTP error occurred")

# The 'else' block only runs if everything in the 'try' block 
# worked perfectly with zero errors.
else:
    # Convert the raw website data into a readable format (JSON).
    result = response.json()
    # Show the final data on the screen.
    print(result)
