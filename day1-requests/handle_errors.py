import requests

urls = [
    'https://api.github.com/users/github',
    'https://api.github.com/users/thisuserdoesnotexist123456',
    'https://invalidurl.fake'
]

for url in urls:
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"Sucess: {url}")

        else:
            print(f"x Error{response.status_code}: {url}")

    except requests.exceptions.RequestException as e:
        print(f"x Failed to connect: {url}")
        print(f" Error: {e}")
