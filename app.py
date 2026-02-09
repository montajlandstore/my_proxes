import requests
import random

def get_joke():
    url = 'https://api.deepseek.io/jokes/random'
    response = requests.get(url)
    if response.status_code == 200:
        joke_data = response.json()
        return joke_data['joke']
    else:
        return 'No joke available at the moment.'

if __name__ == '__main__':
    print(get_joke())