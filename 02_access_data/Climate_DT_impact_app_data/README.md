
# Climate DT impact sector application data

The ´get_app_data.py´ module contains keys and example functions to list and download application data

The following steps describes the basic data access using IPython and provides a starting point to explore more deeply. When downloading, please note
that the datasets can be very large, so more scrutiny than shown below is adviced.

```bash
ipython
```

```python
In [2]: from get_app_data import *
Please input your DestinE Service Platform username or email: <username>
Please input your DestinE Service Platform password: <password>

In [3]: data = dump_WILDFIRES_FWI_json(token)

In [4]: data["features"][0]["assets"].keys()
Out[4]: dict_keys(['1991_fwi_basic_and_days.nc', '1991_fwi_dailyclim_Africa.nc', '1991_fwi_dailyclim_Antarctica.nc', '1991_fwi_dailyclim_Asia.nc', '1991_fwi_dailyclim_Europe.nc', '1991_fwi_dailyclim_NorthAmerica.nc', '1991_fwi_dailyclim_Oceania.nc', '1991_fwi_dailyclim_SouthAmerica.nc', '1991_fwi_quantiles.nc', 'downloadLink'])

In [5]: data["features"][1]["assets"].keys()
Out[5]: dict_keys(['1991_01_01_T12_00_fwi.nc', '1991_01_02_T12_00_fwi.nc', '1991_01_03_T12_00_fwi.nc', '1991_01_04_T12_00_fwi.nc', '1991_01_05_T12_00_fwi.nc', '1991_01_06_T12_00_fwi.nc', '1991_01_07_T12_00_fwi.nc', '1991_01_08_T12_00_fwi.nc', '1991_01_09_T12_00_fwi.nc', '1991_01_10_T12_00_fwi.nc', '1991_01_11_T12_00_fwi.nc', '1991_01_12_T12_00_fwi.nc', '1991_01_13_T12_00_fwi.nc', '1991_01_14_T12_00_fwi.nc', '1991_01_15_T12_00_fwi.nc', '1991_01_16_T12_00_fwi.nc', '1991_01_17_T12_00_fwi.nc', '1991_01_18_T12_00_fwi.nc', '1991_01_19_T12_00_fwi.nc', '1991_01_20_T12_00_fwi.nc', '1991_01_21_T12_00_fwi.nc', '1991_01_22_T12_00_fwi.nc', '1991_01_23_T12_00_fwi.nc', '1991_01_24_T12_00_fwi.nc', '1991_01_25_T12_00_fwi.nc', '1991_01_26_T12_00_fwi.nc', '1991_01_27_T12_00_fwi.nc', '1991_01_28_T12_00_fwi.nc', '1991_01_29_T12_00_fwi.nc', '1991_01_30_T12_00_fwi.nc', '1991_01_31_T12_00_fwi.nc', 'downloadLink'])

In [6]: download_WILDFIRE_FWI_clim("1991_fwi_dailyclim_Europe.nc", token)

In [7]: download_WILDFIRE_FWI_daily('1991_01_01_T12_00_fwi.nc', token)

In [3]: !ls *.nc 
1991_01_01_T12_00_fwi.nc  1991_fwi_dailyclim_Europe.nc

In [4]: clim = xr.open_dataset("1991_fwi_dailyclim_Europe.nc")

In [5]: clim
Out[5]: 
<xarray.Dataset> Size: 6kB
Dimensions:  (time: 365)
Coordinates:
  * time     (time) datetime64[ns] 3kB 1991-01-01T12:00:00 ... 1991-12-31T12:...
Data variables:
    fwi      (time) float64 3kB ...
Attributes: (12/14)
    dataset:      climate-dt
    generation:   2
    type:         fc
    levtype:      sfc
    model:        IFS-NEMO
    class:        d1
    ...           ...
    resolution:   high
    expver:       0001
    domain:       Europe
    year:         1991
    activity:     baseline
    experiment:   hist

In [6]: daily = xr.open_dataset("1991_01_01_T12_00_fwi.nc")

In [7]: daily
Out[7]: 
<xarray.Dataset> Size: 207MB
Dimensions:  (time: 1, lat: 3600, lon: 7200)
Coordinates:
  * time     (time) datetime64[ns] 8B 1991-01-01T12:00:00
  * lat      (lat) float64 29kB -89.97 -89.92 -89.88 ... 89.88 89.92 89.97
  * lon      (lon) float64 58kB 0.0 0.05 0.1 0.15 ... 359.8 359.9 359.9 359.9
Data variables:
    fwi      (time, lat, lon) float64 207MB ...
Attributes: (12/13)
    activity:     baseline
    dataset:      climate-dt
    experiment:   hist
    generation:   2
    type:         fc
    levtype:      sfc
    ...           ...
    class:        d1
    realization:  1
    stream:       clte
    resolution:   high
    expver:       0001
    history:      Created on 2025-12-18 16:09:31


```

For more information, please consider the notebooks in <https://github.com/DestinE-Climate-DT/climatedt-community-resources/tree/main/example_apps>

