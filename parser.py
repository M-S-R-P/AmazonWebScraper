import requests
from bs4 import BeautifulSoup

def parse_page(response: requests.Response) -> BeautifulSoup:

    soup = BeautifulSoup(response.text, 'lxml')
    print("Page parsed successfully:")
    return soup

    return soup