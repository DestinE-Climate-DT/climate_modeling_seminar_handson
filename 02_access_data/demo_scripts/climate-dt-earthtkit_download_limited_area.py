"""
Retrieve ClimateDT data for:

1. The complete model field
2. A limited-area bounding box

The example demonstrates how a spatial subset can significantly
reduce the amount of retrieved data.

Parameter:
    167 = 2 metre temperature (2t)

Dataset:
    ClimateDT historical simulation

Model:
    IFS-FESOM
"""

import earthkit.data as ekd

# ------------------------------------------------------------------
# DESP Polytope endpoint
# ------------------------------------------------------------------

ADDRESS = "polytope.lumi.apps.dte.destination-earth.eu"

# ------------------------------------------------------------------
# Base request
# ------------------------------------------------------------------

base_request = {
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
# Download complete field
# ------------------------------------------------------------------

print("Downloading full domain...")

data_full = ekd.from_source(
    "polytope",
    "destination-earth",
    base_request,
    stream=False,
    address=ADDRESS,
)

# ------------------------------------------------------------------
# Create a bounding-box request
#
# Example region:
# Western Europe
#
# Upper left corner:
#     53.55N, 2.76E
#
# Lower right corner:
#     50.66N, 7.86E
# ------------------------------------------------------------------

bbox_request = dict(base_request)

bbox_request["feature"] = {
    "type": "boundingbox",
    "points": [
        [53.55, 2.76],
        [50.66, 7.86],
    ],
}

print("Downloading bounding-box subset...")

data_bbox = ekd.from_source(
    "polytope",
    "destination-earth",
    bbox_request,
    stream=False,
    address=ADDRESS,
)

# ------------------------------------------------------------------
# Convert to xarray
# ------------------------------------------------------------------

ds_full = data_full.to_xarray()
ds_bbox = data_bbox.to_xarray()

# ------------------------------------------------------------------
# Show dataset summary
# ------------------------------------------------------------------

print("\nFULL FIELD")
print("=" * 50)
print(ds_full)

print("\nBOUNDING BOX")
print("=" * 50)
print(ds_bbox)

# ------------------------------------------------------------------
# Inspect available variables
# ------------------------------------------------------------------

variable_name = list(ds_full.data_vars)[0]

print(f"\nVariable name: {variable_name}")

# ------------------------------------------------------------------
# Compare array sizes
# ------------------------------------------------------------------

full_size = ds_full[variable_name].size
bbox_size = ds_bbox[variable_name].size

print("\nGrid point comparison")
print("-" * 25)

print(f"Full field points : {full_size:,}")
print(f"Subset points     : {bbox_size:,}")

if full_size > 0:
    reduction = 100 * (1 - bbox_size / full_size)
    print(f"Reduction         : {reduction:.1f}%")

# ------------------------------------------------------------------
# Show coordinates
# ------------------------------------------------------------------

print("\nFull field coordinates")
print(ds_full.coords)

print("\nBounding box coordinates")
print(ds_bbox.coords)

# ------------------------------------------------------------------
# Basic statistics
# ------------------------------------------------------------------

full_field = ds_full[variable_name]
bbox_field = ds_bbox[variable_name]

print("\nStatistics")
print("-" * 25)

print(
    f"Full field mean temperature : "
    f"{float(full_field.mean()):.2f}"
)

print(
    f"Subset mean temperature     : "
    f"{float(bbox_field.mean()):.2f}"
)
