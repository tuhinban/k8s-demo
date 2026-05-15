import requests
import time
import os

server_url = os.getenv('SERVER_URL', 'http://localhost:5000')

print(f"Starting client, connecting to {server_url}...")

while True:
    try:
        response = requests.get(server_url)
        print(f"Response from server: {response.text.strip()}")
    except Exception as e:
        print(f"Error connecting to server: {e}")
    
    time.sleep(2)
