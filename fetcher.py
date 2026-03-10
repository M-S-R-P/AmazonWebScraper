from constants import CUSTOM_HEADERS
import requests

def fetch_page(session: requests.Session, url: str) -> requests.Response:

    response = session.get(url)
    response.raise_for_status()

    print()
    print("Page fetched successfully:", response.status_code)
    print()

    with open("page.html", "w", encoding='utf-8') as file:
        file.write(response.text)

    return response