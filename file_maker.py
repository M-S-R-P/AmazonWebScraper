import pandas as pd
import json
from dataclasses import asdict

from models import Product

def generate_files(product_details: list[Product], search_terms) -> None:

    base_file_name = '_'.join(search_terms)
    dict_list = [asdict(product) for product in product_details]

    print()
    print("Writing files...")
    with open('./result_data/' + base_file_name + '.json', 'w', encoding='utf-8') as file:
        json.dump(dict_list, file, ensure_ascii=False, indent=4)

    data = pd.read_json('./result_data/' + base_file_name + '.json')
    data.to_csv('./result_data/' + base_file_name + '.csv', index=True)
    print("Finished writing")
    print()