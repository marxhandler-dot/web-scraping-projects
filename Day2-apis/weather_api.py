import requests  # Library used to send HTTP requests to the internet
import os        # Library to interact with your computer's operating system
from dotenv import load_dotenv  # Library to load secret keys from a .env file

# Load variables from a .env file into the script's environment
load_dotenv()

# Initialize an empty list to store the weather data for each city
cities = []

# Fetch the API key that was stored in the .env file for security
api_key = os.getenv("API_KEY")

# Start an infinite loop to keep the program running until the user chooses to exit
while True:
    try:
        # Display the menu options to the user
        print("""
Enter the following number:
1. Enter the name of a city to add to your list
2. Exit
""")
        user = input("What's your choice?: ")
        
        if user == "1":
            # Get city name and convert to lowercase to keep inputs consistent
            city = input("Please enter city name: ").lower()
            
            # Construct the API URL with the city name, your API key, and metric units (Celsius)
            url = (f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric")
            
            # Use a 'User-Agent' header to tell the server what kind of device is making the request
            my_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
            
            # Send the request to OpenWeatherMap and store the response
            response = requests.get(url, headers=my_headers)
            
            # Convert the raw response data into a Python dictionary (JSON format)
            result = response.json()
            
            # Check the status code (cod). 200 means the city was found successfully
            if result['cod'] == 200:
                cities.append(result)  # Add the weather data dictionary to our list
                print(f"{city} has been added to the list.")
            else:
                # If the API returns something other than 200 (like 404), the city wasn't found
                print("City is not found")

        elif user == "2":
            # Stop the loop and move to the file-saving part of the script
            break

        else:
            # Handle cases where the user types something other than 1 or 2
            print("Invalid input! Please choose between 1 and 2")
            
    except Exception as e:
        # If the internet is down or another error occurs, catch it so the program doesn't crash
        print(f"The request has failed {e}")

# Open (or create) a file named 'cities.txt' in write mode ('w')
with open("cities.txt", "w", encoding="utf-8") as f:
     # Iterate through every city dictionary stored in our list
     for city in cities:
        # Print the formatted weather data to the console
        # :.1f rounds the temperature to 1 decimal place
        print(f"City: {city['name']} | Weather: {city['weather'][0]['description']} | Temperature: {city['main']['temp']:.1f}")
        
        # Write that same data into the text file, ending with a new line (\n)
        f.write(f"{city['name']}, {city['weather'][0]['description']}, {city['main']['temp']:.1f}\n")

print("Text file saved successfully!")
