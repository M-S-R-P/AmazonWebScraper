from urllib.parse import quote_plus
from constants import BASE_URL

def build_url(search_terms: list[str]) -> str:

    final_url = BASE_URL + quote_plus(' '.join(search_terms))
    print("URL generated: " + final_url)

    return final_url