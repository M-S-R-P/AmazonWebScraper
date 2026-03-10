from bs4 import BeautifulSoup
from models import Product

def extract_details(soup: BeautifulSoup) -> list[Product]:

    products = soup.select('div[data-component-type = "s-search-result"]')
    product_details = []

    print()
    print("Beginning extraction...")
    product_num = 1

    for product in products:

        print("Extracting product " + str(product_num))
        product_num += 1

        try:
            name_element = product.select_one('div[data-cy="title-recipe"] h2')
            name = name_element['aria-label']
            if name[:12] == "Sponsored Ad":
                print("Ignoring sponsored ad")
                continue

        except AttributeError:
            print("name not found, skipping the product")
            print(product.prettify())
            continue

        price_element = product.select_one('.a-price-whole')
        price = price_element.get_text(strip = True) if price_element else None

        rating_element = product.select_one('span.a-icon-alt')
        rating = rating_element.get_text(strip = True).split()[0] if rating_element else None

        image_element = product.select_one('img.s-image')
        image_url = image_element['src']

        url_element = product.select_one('div[data-cy="title-recipe"] a')
        url = 'https://amazon.in' + url_element['href']

        if name or url:
            product_details.append(Product(name, price, rating ,image_url, url))

    print()
    print("Finished extracting: " + str(len(product_details)) + " products")
    print()

    return product_details