import requests
from bs4 import BeautifulSoup

def load_url(url):
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        return soup.get_text(separator=" ")
    except Exception as e:
        raise RuntimeError(f"Failed URL: {url} | {str(e)}")