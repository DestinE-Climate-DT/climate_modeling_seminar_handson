

import requests
import json
import destinelab as de
from getpass import getpass
import xarray as xr

ENERGY_INDICATORS_ID = "EO.BSC.DAT.ENERGY_INDICATORS"
WILDFIRE_FWI_ID = "EO.FMI.DAT.DESTINE_CLIMATE_WILDFIRE_FWI"
HYDROLAND_ID = "EO.UFZ.DAT.HYDROLAND"
HYDROMET_ID = "EO.DWD.STAT.HYDROMET_EXTREMES"

HDA_URL = "https://hda.data.destination-earth.eu/stac/v2/search"

## Some pre-fetched filenames to try out
europe_clim = "1991_fwi_dailyclim_Europe.nc"
fwi_daily = "1991_01_01_T12_00_fwi.nc"


## Functions adapted from the Climate DT User Guide
## ---------------------------------------------------

def authenticate():
    
    DESP_USERNAME = input("Please input your DestinE Service Platform username or email: ")
    DESP_PASSWORD = getpass("Please input your DestinE Service Platform password: ")

    auth = de.AuthHandler(DESP_USERNAME, DESP_PASSWORD)
    access_token = auth.get_token()
    token = {"Authorization": f"Bearer {access_token}"}

    return token


def search_data(APP_ID, token):
     
    BODY = {
        "collections": [APP_ID],
        "datetime": "1991-01-01T00:00:00Z/1991-01-02T00:00:00Z",
        "sortby": [{"field": "datetime", "direction": "desc"}],
    }

    # Notice: HDA is a different access interface vs polytope
    product=requests.post(HDA_URL,
            json=BODY, headers=token)

    if(product.status_code!= 200):
          (print(product.text))

    return product.json() ## convert to json


def print_contents(product):
    for i, item in enumerate(product["features"]):
        print(f"{i}: {item['id']}")


def dump_WILDFIRES_FWI_json(token=None):
    if not token:
        token = authenticate()
    wildfire = search_data(WILDFIRE_FWI_ID, token)
    with open("wildfires.json", "w") as f:
        json.dump(wildfire,f,indent=4)
    return wildfire


def download_WILDFIRE_FWI_clim(filename, token=None):
    if not token:
        token = authenticate()
    
    data = search_data(WILDFIRE_FWI_ID, token)
    ## Note: climatologies are the first item of the "features" list in this case
    download_url = data["features"][0]["assets"][filename]["href"]
    resp = requests.get(download_url,stream=True,headers=token)
    resp.raise_for_status()

    with open(filename, "wb") as f:
        for chunk in resp.iter_content(chunk_size=1048576):
            if chunk:
                f.write(chunk)


def download_WILDFIRE_FWI_daily(filename, token=None):
    if not token:
        token = authenticate()

    data = search_data(WILDFIRE_FWI_ID, token)
    ## Note: daily fields are the second item of the "features" list in this case
    download_url = data["features"][1]["assets"][filename]["href"]
    resp = requests.get(download_url,stream=True,headers=token)
    resp.raise_for_status()

    with open(filename, "wb") as f:
        for chunk in resp.iter_content(chunk_size=1048576):
            if chunk:
                f.write(chunk)

token = authenticate()














    
