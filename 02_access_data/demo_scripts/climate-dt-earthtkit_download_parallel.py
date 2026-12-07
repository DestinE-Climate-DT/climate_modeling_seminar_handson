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

print(f" Downloaded {len(handles)} fields ")


# ----------------------------------------------------------------------
# Combine data objects directly (probably the way to go for most cases)
# ----------------------------------------------------------------------

print("\n Combine data objects directly")
combined = ekd.concat(*handles)
print("Contents of combined data")
print(combined.to_fieldlist().ls())

# ------------------------------------------------------------------
# ** OR ** convert to xarray and combine
# ------------------------------------------------------------------

print("\n Convert to xarray date by date")
datasets_xr = []

for i, handle in enumerate(handles):

    print(f"\nProcessing date {dates[i]}")

    ds = handle.to_xarray()

    print(ds)

    datasets_xr.append(ds)

print("\nCombining datasets...")

combined_xr = xr.concat(
                    datasets_xr,
                    dim="time"
                )

print(combined_xr)

print("\nVariables:")

for var in combined_xr.data_vars:
    print("-", var)



# ------------------------------------------------------------------
# Save result
# ------------------------------------------------------------------

output_file = "climate_dt_temperature_timeseries.nc"

## xarray can be directly pushed to netcdf. From (Grib) data object can push to disk with 
## data.to_target("file", <filename.grib>), or data.to_xarray().to_netcdf(...)
combined_xr.to_netcdf(output_file)
print(f"\nSaved: {output_file}")
