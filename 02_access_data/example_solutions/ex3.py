"""
Example 3
=========

Download ClimateDT upper-air data on multiple pressure levels.

This example demonstrates:

1. Accessing ClimateDT projection data
2. Downloading a variable on several pressure levels
3. Converting EarthKit data to xarray
4. Exploring available dimensions and coordinates
5. Accessing data for individual pressure levels

Dataset:
    ClimateDT projections

Model:
    ICON

Experiment:
    SSP3-7.0

Pressure levels:
    850 hPa
    500 hPa
    200 hPa
"""

import earthkit.data as ekd

# ------------------------------------------------------------------
# DESP Polytope endpoint
# ------------------------------------------------------------------

address = "polytope.lumi.apps.dte.destination-earth.eu"

# ------------------------------------------------------------------
# ClimateDT request
# ------------------------------------------------------------------

request = {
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
    "param": "133",
    "levtype": "pl",
    "level": "850/500/200",
    "date": "20200101",
    "time": "0000",
}

# ------------------------------------------------------------------
# Download data
# ------------------------------------------------------------------

print("Downloading ClimateDT pressure-level data...")

data = ekd.from_source(
    "polytope",
    "destination-earth",
    request,
    stream=False,
    address=address,
)

# ------------------------------------------------------------------
# Inspect returned object
# ------------------------------------------------------------------

print("\nEarthKit object type:")
print(type(data))

# ------------------------------------------------------------------
# Convert to xarray
# ------------------------------------------------------------------

print("\nConverting to xarray...")

ds = data.to_xarray()

print(ds)

# ------------------------------------------------------------------
# Dataset overview
# ------------------------------------------------------------------

print("\nDimensions:")
print(ds.dims)

print("\nCoordinates:")
print(list(ds.coords))

print("\nVariables:")
print(list(ds.data_vars))

# ------------------------------------------------------------------
# Automatically discover variable name
# ------------------------------------------------------------------

variable_name = list(ds.data_vars)[0]

print(f"\nWorking with variable: {variable_name}")

field = ds[variable_name]

print(field)

# ------------------------------------------------------------------
# Show available pressure levels
# ------------------------------------------------------------------

if "level" in ds.coords:
    print("\nPressure levels:")
    print(ds["level"].values)

# ------------------------------------------------------------------
# Inspect one pressure level
# ------------------------------------------------------------------

try:
    field_500 = field.sel(level=500)

    print("\nData at 500 hPa:")
    print(field_500)

    print("\nStatistics at 500 hPa")
    print(f"Minimum: {field_500.min().values}")
    print(f"Maximum: {field_500.max().values}")
    print(f"Mean   : {field_500.mean().values}")

except Exception:
    print("\nCould not select level=500.")
    print("Check dataset coordinates.")

# ------------------------------------------------------------------
# Convert to NumPy
# ------------------------------------------------------------------

print("\nConvert to NumPy")

values = field.values

print(type(values))
print(values.shape)

# ------------------------------------------------------------------
# Save as NetCDF
# ------------------------------------------------------------------

output_file = "climate_dt_pressure_levels.nc"

ds.to_netcdf(output_file)

print(f"\nSaved dataset to {output_file}")
