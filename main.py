from session_maker import session_init
from input_handler import input_receiver
from url_builder import build_url
from fetcher import fetch_page
from parser import parse_page
from extractor import extract_details
from file_maker import generate_files

# Initialize session
print("Initializing session...")
session = session_init()
print("Session initialized")

# Take user input
search_terms = input_receiver()

# Build url
url = build_url(search_terms)

# Fetch the search result page
search_page = fetch_page(session, url)

# Parse the HTML response
parsed_page = parse_page(search_page)

# Extract the product details
product_details = extract_details(parsed_page)

# Generate files
generate_files(product_details, search_terms)

print("Scraping completed.")