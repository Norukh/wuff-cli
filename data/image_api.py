import requests
import shutil
from pathlib import Path

IMAGE_API_URL = "https://random.dog/woof.json?filter=mp4,webm"

def create_dog_image(filename, output_path):
    image_api_response = requests.get(IMAGE_API_URL)
    image_api_response.raise_for_status()

    image_url = image_api_response.json()['url']

    # add file extension from api
    filename = filename + "." + image_url.split('.')[-1]

    output_path = Path(output_path) / filename
    
    img_response = requests.get(image_url, stream=True)
    with open(output_path, 'wb') as out_file:
        shutil.copyfileobj(img_response.raw, out_file)
    del img_response

    return out_file.name

