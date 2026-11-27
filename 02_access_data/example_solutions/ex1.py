"""
Example 1
=========

Download two ClimateDT variables from DESP using EarthKit Data
and combine them using xarray.

This example demonstrates:

1. Connecting to DESP/Polytope
2. Downloading two variables
3. Converting EarthKit objects to xarray
4. Inspecting metadata and dimensions
5. Combining variables into a single dataset
6. Accessing data values using xarray

Tested with:
    earthkit-data >= 1.3
    polytope-client >= 0.7.10
"""

# EarthKit Data API
import earthkit.data as ekd

# Xarray is the recommended analysis interface
import xarray as xr

# ------------------------------------------------------------------
# DESP Polytope endpoint
# ------------------------------------------------------------------

address = "polytope.lumi.apps.dte.destination-earth.eu"


# ------------------------------------------------------------------
# Helper function to download one field
# ------------------------------------------------------------------

def get_data(request):
    """
    Download a single ClimateDT field from DESP.

    Parameters
    ----------
    request : dict
        Polytope request dictionary

    Returns
    -------
    GribData
        EarthKit data object
    """

    return ekd.from_source(
        "polytope",
        "destination-earth",
        request,
        stream=False,
        address=address,
    )


# ------------------------------------------------------------------
# Request 1:
# Parameter 167 = 2 metre temperature (2t)
# ------------------------------------------------------------------

request_temperature = {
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
    "date": "20100102",
    "time": "0000",
}

# ------------------------------------------------------------------
# Request 2:
# Parameter 168 = 2 metre dewpoint temperature (2d)
# ------------------------------------------------------------------

request_dewpoint = {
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
    "param": "168",
    "levtype": "sfc",
    "date": "20100102",
    "time": "0000",
}


# ------------------------------------------------------------------
# Download both variables
# ------------------------------------------------------------------

print("Downloading temperature...")
temp_data = get_data(request_temperature)

print("Downloading dewpoint temperature...")
dewpoint_data = get_data(request_dewpoint)


# ------------------------------------------------------------------
# Inspect EarthKit objects
# ------------------------------------------------------------------

print("\nEarthKit object type:")
print(type(temp_data))


# ------------------------------------------------------------------
# Convert to xarray datasets
# ------------------------------------------------------------------

print("\nConverting to xarray...")

temp_ds = temp_data.to_xarray()
dewpoint_ds = dewpoint_data.to_xarray()

print("\nTemperature dataset:")
print(temp_ds)

print("\nDewpoint dataset:")
print(dewpoint_ds)


# ------------------------------------------------------------------
# Access a variable
# ------------------------------------------------------------------

print("\nTemperature variable:")

temp_var = temp_ds["2t"]

print(temp_var)
print(f"Shape      : {temp_var.shape}")
print(f"Minimum    : {temp_var.min().values}")
print(f"Maximum    : {temp_var.max().values}")


# ------------------------------------------------------------------
# Convert to NumPy array
# ------------------------------------------------------------------

print("\nConvert temperature field to NumPy:")

temp_array = temp_var.values

print(type(temp_array))
print(temp_array.shape)


# ------------------------------------------------------------------
# Combine datasets
# ------------------------------------------------------------------
#
# Older EarthKit examples used:
#
#     combined = data + data2
#
# This no longer works with current versions.
#
# The recommended approach is to combine the xarray datasets.
# ------------------------------------------------------------------

print("\nCombining datasets...")

combined = xr.merge([temp_ds, dewpoint_ds])

print(combined)


# ------------------------------------------------------------------
# Show available variables
# ------------------------------------------------------------------

print("\nVariables in combined dataset:")

print(list(combined.data_vars))


# ------------------------------------------------------------------
# Save to NetCDF (optional)
# ------------------------------------------------------------------

output_file = "climate_dt_combined.nc"

combined.to_netcdf(output_file)

print(f"\nSaved combined dataset to: {output_file}")
