"""
Example 2
=========

Download a single ClimateDT field from DESP using EarthKit Data
and inspect it using latest EarthKit + xarray workflows.

Parameter:
    228164 = Total precipitation (example ClimateDT variable)

Tested with:
    earthkit-data >= 1.3
"""

# Import the EarthKit Data package directly
import earthkit.data as ekd

# Polytope endpoint
address = "polytope.mn5.apps.dte.destination-earth.eu"

# ClimateDT request
request = {
    "activity": "baseline",
    "class": "d1",
    "dataset": "climate-dt",
    "experiment": "cont",
    "expver": "0001",
    "generation": "2",
    "model": "ifs-nemo",
    "realization": "1",
    "resolution": "high",
    "stream": "clte",
    "type": "fc",
    "param": "228164",
    "levtype": "sfc",
    "date": "19960610",
    "time": "0000",
}

print("Requesting ClimateDT data...")

# Download data into memory
data = ekd.from_source(
    "polytope",
    "destination-earth",
    request,
    stream=False,
    address=address,
)

# ------------------------------------------------------------------
# Inspect the returned EarthKit object
# ------------------------------------------------------------------

print("\nEarthKit object type:")
print(type(data))

print("\nEarthKit object:")
print(data)

# ------------------------------------------------------------------
# Convert to xarray (recommended workflow)
# ------------------------------------------------------------------

print("\nConverting to xarray Dataset...\n")

ds = data.to_xarray()

print(ds)

# ------------------------------------------------------------------
# Show available variables
# ------------------------------------------------------------------

print("\nVariables available:")

for var in ds.data_vars:
    print(f" - {var}")

# ------------------------------------------------------------------
# Inspect first variable
# ------------------------------------------------------------------

variable_name = list(ds.data_vars)[0]

print(f"\nInspecting variable: {variable_name}")

field = ds[variable_name]

print(field)

# ------------------------------------------------------------------
# Convert to NumPy
# ------------------------------------------------------------------

values = field.values

print("\nNumPy array information")
print("----------------------")
print(f"Shape   : {values.shape}")
print(f"Minimum : {values.min()}")
print(f"Maximum : {values.max()}")

# ------------------------------------------------------------------
# Optional: save locally
# ------------------------------------------------------------------

output_file = "climate_dt_example.nc"

ds.to_netcdf(output_file)

print(f"\nSaved dataset to {output_file}")
