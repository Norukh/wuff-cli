import requests
import csv
from datetime import date
from rich.console import Console

WUFF_API_URL = "https://ckan.opendata.swiss/api/3/action/package_show?id=hundenamen-aus-dem-hundebestand-der-stadt-zurich2"

console = Console()

def get_csv_dict():
    resource_dict = dict()
    wuff_api_response = requests.get(WUFF_API_URL)
    wuff_api_response.raise_for_status()
    
    for resource in wuff_api_response.json()["result"]["resources"]:
        res_year = int(resource['name']['de'][:4])
        resource_dict[res_year] = resource['url']

    return resource_dict


def get_dogs_list(year=date.today().year):
    dogs_list = list()

    csv_dict = get_csv_dict()

    latest_year = max(csv_dict.keys())
    csv_url = csv_dict.get(year)

    if csv_url is None:
        csv_url = csv_dict.get(latest_year)
        year = latest_year
    
    csv_response = requests.get(csv_url)
    csv_response.raise_for_status()

    # ensure that the encoding is UTF-8
    csv_response.encoding = csv_response.apparent_encoding
    all_lines = csv_response.text.splitlines()
    
    reader = csv.DictReader(all_lines)
    for line in reader:
        dogs_list.append(line)
    
    return dogs_list, year