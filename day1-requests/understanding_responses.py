import requests

users = ['torvalds', 'gvanrossum', 'github']

for username in users:
    response = requests.get(f'https://api.github.com/users/{username}')

    if response.status_code == 200:
        data = response.json()
        print(f"\n---{username}---")
        print(f"Name: {data.get('name', 'N/A')}")
        #Fix: Handle None bio properly
        bio = data.get('bio') or 'No bio'
        print(f"Bio: {bio[:50]}...")

        print(f"Public Repos: {data['public_repos']}")
        print(f"Followers: {data['followers']}")
        #--ADDED LINES--
        print(f"Company: {data.get('company') or 'Independent'}")
        print(f"Location: {data.get('location') or 'Undisclosed'}")
