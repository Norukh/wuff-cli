import requests
import csv
from datetime import date

WUFF_API_URL = "https://ckan.opendata.swiss/api/3/action/package_show?id=hundenamen-aus-dem-hundebestand-der-stadt-zurich2"

# TODO: Change to latest year
def get_csv_url(year):
    wuff_api_response = requests.get(WUFF_API_URL)
    return wuff_api_response.json()["result"]["resources"][0]['url']


def get_dogs_list(year=date.today().year):
    dogs_list = list()

    csv_url = get_csv_url(year)
    csv_response = requests.get(csv_url)

    # ensure that the encoding is UTF-8
    csv_response.encoding = csv_response.apparent_encoding
    all_lines = csv_response.text.splitlines()
    
    reader = csv.DictReader(all_lines)
    for line in reader:
        dogs_list.append(line)
    
    return dogs_list