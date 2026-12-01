

import requests
import json
import destinelab as de
from getpass import getpass

ENERGY_INDICATORS_ID = "EO.BSC.DAT.ENERGY_INDICATORS"
WILDFIRE_FWI_ID = "EO.FMI.DAT.DESTINE_CLIMATE_WILDFIRE_FWI"
HYDROLAND_ID = "EO.UFZ.DAT.HYDROLAND"
HYDROMET_ID = "EO.DWD.STAT.HYDROMET_EXTREMES"


## Functions adapted from the Climate DT User Guide
## ---------------------------------------------------

def authenticate():
    
    DESP_USERNAME = input("Please input your DestinE Service Platform username or email: ")
    DESP_PASSWORD = getpass("Please input your DestinE Service Platform password: ")

    auth = de.AuthHandler(DESP_USERNAME, DESP_PASSWORD)
    access_token = auth.get_token()
    auth_headers = {"Authorization": f"Bearer {access_token}"}

    return auth_headers


def search_data(APP_ID, auth):
     
    BODY = {
        "collections": [APP_ID]
    }

    # Notice: HDA is a different access interface vs polytope
    product=requests.post("https://hda.data.destination-earth.eu/stac/v2/search",
            json=BODY, headers=auth)

    if(product.status_code!= 200):
          (print(product.text))

    return product.json() ## convert to json

def print_contents(product):
    for i, item in enumerate(product["features"]):
        print(f"{i}: {item['id']}")


def download(product, item_ind, auth):
    # item_ind = index of the required item
    item = product["features"][item_ind]
    item_id = item["id"]
    download_url = item["assets"]["downloadLink"]["href"]

    response = requests.get(download_url,stream=True,headers=auth)

    # If the request was successful, download the file
    if (response.status_code == 200):
        print("Downloading ...")
        filename = item_id + ".zip"
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=1024):
                if chunk:
                    f.write(chunk)
                    f.flush()    
    
