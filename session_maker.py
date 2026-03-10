import requests

from constants import CUSTOM_HEADERS

def session_init() -> requests.Session:

    session = requests.Session()
    session.headers.update(CUSTOM_HEADERS)

    return session