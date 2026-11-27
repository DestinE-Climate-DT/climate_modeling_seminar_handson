"""
Example 4
=========

Download multiple ClimateDT variables using EarthKit Data.

This example demonstrates two approaches:

1. Multiple parallel requests
2. A single request containing multiple parameters

The returned datasets are converted to xarray and merged
for further analysis.

Tested with:
    earthkit-data >= 1.3
    polytope-client >= 0.7.10
"""

import concurrent.futures as cf

import earthkit.data as ekd
import xarray as xr

# ------------------------------------------------------------------
# DESP endpoint
# ------------------------------------------------------------------

ADDRESS = "polytope.lumi.apps.dte.destination-earth.eu"

# ------------------------------------------------------------------
# Build a Polytope request
# ------------------------------------------------------------------

def make_request(param):
    """
    Create a ClimateDT request.

    Parameters
    ----------
    param : str
        ClimateDT parameter id
        Example:
            165 = 10u
            166 = 10v
            167 = 2t
            168 = 2d
    """

    return {
        "activity": "projections",
        "class": "d1",
        "dataset": "climate-dt",
        "experiment": "ssp3-7.0",
        "expver": "0001",
        "generation": "2",
        "model": "icon",
        "realization": "1",
        "resolution": "high",
        "stream": "clte",
        "type": "fc",
        "param": param,
        "levtype": "sfc",
        "date": "20200101",
        "time": "0000",
    }


# ------------------------------------------------------------------
# Download data
# ------------------------------------------------------------------

def get_data(param):
    """
    Download one parameter from ClimateDT.
    """

    request = make_request(param)

    return ekd.from_source(
        "polytope",
        "destination-earth",
        request,
        stream=False,
        address=ADDRESS,
    )


# ------------------------------------------------------------------
# Select retrieval method
# ------------------------------------------------------------------

GET_PARALLEL = True

# Example parameters:
#
# 165 = 10 metre U wind
# 166 = 10 metre V wind
# 167 = 2 metre temperature
# 168 = 2 metre dewpoint temperature

PARAMETERS = ["165", "166", "167", "168"]


# ------------------------------------------------------------------
# Method 1: parallel downloads
# ------------------------------------------------------------------

if GET_PARALLEL:

    print("Downloading parameters in parallel...")

    with cf.ThreadPoolExecutor(max_workers=4) as executor:

        futures = [
            executor.submit(get_data, p)
            for p in PARAMETERS
        ]

        handles = [f.result() for f in futures]


# ------------------------------------------------------------------
# Method 2: single multi-variable request
# ------------------------------------------------------------------

else:

    print("Downloading using a single request...")

    parameter_string = "/".join(PARAMETERS)

    handles = [
        get_data(parameter_string)
    ]


# ------------------------------------------------------------------
# Convert EarthKit objects to xarray
# ------------------------------------------------------------------

datasets = []

for index, handle in enumerate(handles):

    print(f"\nDataset {index + 1}")
    print(type(handle))

    ds = handle.to_xarray()

    print(ds)

    datasets.append(ds)


# ------------------------------------------------------------------
# Combine datasets
# ------------------------------------------------------------------

print("\nMerging datasets...")

combined = xr.merge(datasets)

print(combined)


# ------------------------------------------------------------------
# List available variables
# ------------------------------------------------------------------

print("\nVariables retrieved:")

for variable in combined.data_vars:
    print(f" - {variable}")


# ------------------------------------------------------------------
# Example access to retrieved variables
# ------------------------------------------------------------------

for variable in combined.data_vars:

    field = combined[variable]

    print(f"\nVariable: {variable}")
    print(f"Shape : {field.shape}")

    try:
        print(f"Min   : {field.min().values}")
        print(f"Max   : {field.max().values}")
    except Exception:
        pass


# ------------------------------------------------------------------
# Save combined dataset
# ------------------------------------------------------------------

output_file = "climate_dt_parallel_variables.nc"

combined.to_netcdf(output_file)

print(f"\nSaved combined dataset to {output_file}")
