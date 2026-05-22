# Import the 'requests' library, which is a tool that allows Python 
# to talk to websites and download information from the internet.
import requests

# This is the "address" (URL) of the specific data we want. 
# In this case, we are asking GitHub for information about the user 'torvalds'.
url = ("https://api.github.com/users/torvalds")

# Here, we tell Python to go to that address and 'get' the data. 
# We save the website's entire response (including status and headers) into a variable called 'response'.
response = requests.get(url)

# The data we got back is in a format called JSON (like a digital filing cabinet). 
# This line translates that digital data into a Python 'dictionary' that we can easily read.
result = response.json()

# Finally, we look inside our 'result' dictionary for the specific label 'public_repos'. 
# This represents the number of public projects the user has, and we print it to the screen.
print(f"public repositories: {result['public_repos']}")
