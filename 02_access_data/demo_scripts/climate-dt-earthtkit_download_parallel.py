"""
Download the same ClimateDT variable for multiple dates in
parallel and combine the results using xarray.

This example demonstrates:

1. Parallel data retrieval using ThreadPoolExecutor
2. Conversion from EarthKit to xarray
3. Combining multiple timesteps
4. Saving the result as NetCDF
"""

import concurrent.futures as cf

import earthkit.data as ekd
import xarray as xr

# ------------------------------------------------------------------
# DESP endpoint
# ------------------------------------------------------------------

ADDRESS = "polytope.lumi.apps.dte.destination-earth.eu"

# ------------------------------------------------------------------
# Build request for a single day
# ------------------------------------------------------------------

def make_request(date):

    return {
        "activity": "baseline",
        "class": "d1",
        "dataset": "climate-dt",
        "experiment": "hist",
        "expver": "0001",
        "generation": "2",
        "model": "ifs-fesom",
        "realization": "1",
        "resolution": "high",
        "stream": "clte",
        "type": "fc",
        "param": "167",
        "levtype": "sfc",
        "date": f"{date}",
        "time": "0000",
    }


# ------------------------------------------------------------------
# Retrieve one date
# ------------------------------------------------------------------

def get_data(date):

    return ekd.from_source(
        "polytope",
        "destination-earth",
        make_request(date),
        stream=False,
        address=ADDRESS,
    )


# ------------------------------------------------------------------
# Dates to retrieve
# ------------------------------------------------------------------

dates = [
    "20100301",
    "20100302",
    "20100303",
    "20100304",
]

print("Downloading data in parallel...")

with cf.ThreadPoolExecutor(max_workers=4) as executor:

    futures = [executor.submit(get_data, d) for d in dates]

handles = [f.result() for f in futures]

print(f"Downloaded {len(handles)} fields")

# ------------------------------------------------------------------
# Convert to xarray
# ------------------------------------------------------------------

datasets = []

for i, handle in enumerate(handles):

    print(f"\nProcessing date {dates[i]}")

    ds = handle.to_xarray()

    print(ds)

    datasets.append(ds)

# ------------------------------------------------------------------
# Combine all datasets
# ------------------------------------------------------------------

print("\nCombining datasets...")

try:

    combined = xr.concat(
        datasets,
        dim="time"
    )

except Exception:

    print(
        "Automatic time concatenation failed."
        " Falling back to merge."
    )

    combined = xr.merge(datasets)

print(combined)

# ------------------------------------------------------------------
# Show variables
# ------------------------------------------------------------------

print("\nVariables:")

for var in combined.data_vars:
    print("-", var)

# ------------------------------------------------------------------
# Save result
# ------------------------------------------------------------------

output_file = "climate_dt_temperature_timeseries.nc"

combined.to_netcdf(output_file)

print(f"\nSaved: {output_file}")
