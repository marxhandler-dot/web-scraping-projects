import requests

url = "http://httpbin.org/headers"

#Test different user agents
user_agents = {
    'Python Default': None, #No custom headers
    'Chrome Windows': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Safari Mac': 'Mozilla/5.0 (Macintosh; Intel Mac OS x 10_15_7) AppleWebKit/605.1.15',
    'Mobile iPhone': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like MAC OS X) AppleWebkit/605.1.15'
}

for name, user_agent in user_agents.items():
    if user_agent:
        headers = {'User-Agent': user_agent}
        response = requests.get(url, headers=headers)

    else:
        response = requests.get(url)

    print(f"\n--- {name} ---")
    print(f"User-Agent sent: {response.json()['headers']['User-Agent']}")