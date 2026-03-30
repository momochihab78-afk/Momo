import requests


def fetch_joke():
    try:
        response = requests.get('https://official-joke-api.appspot.com/jokes/random')
        response.raise_for_status()  # Raise an error for bad responses
        joke = response.json()
        print(f"{joke['setup']} - {joke['punchline']}")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching joke: {e}")


def fetch_multiple_jokes(n):
    for _ in range(n):
        fetch_joke()


if __name__ == '__main__':
    print("Fetching a random joke:")
    fetch_joke()
    
    print("\nFetching multiple jokes:")
    fetch_multiple_jokes(3)