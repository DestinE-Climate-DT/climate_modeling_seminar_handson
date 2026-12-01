
# Climate DT impact sector application data

The ´get_app_data.py´ module contains keys and example functions to list and download application data

The following steps describes the basic data access using IPython and provides a starting point to explore more deeply. When downloading, please note
that the datasets can be very large.

```python
In [1]: from get_app_data import *

In [2]: token = authenticate()
Please input your DestinE Service Platform username or email: <username>
Please input your DestinE Service Platform password: <password>

In [3]: data = search_data(HYDROMET_ID,token)

In [4]: print_contents(data)
0: EO.DWD.STAT.HYDROMET_EXTREMES_20150101T000000_20491231T230000__IFS-NEMO__ssp3-7.0__2__1__projections__5km
1: EO.DWD.STAT.HYDROMET_EXTREMES_20150101T000000_20491231T230000__IFS-FESOM__ssp3-7.0__2__1__projections__5km
2: EO.DWD.STAT.HYDROMET_EXTREMES_20150101T000000_20491231T230000__ICON__ssp3-7.0__2__1__projections__5km
3: EO.DWD.STAT.HYDROMET_EXTREMES_19900101T000000_20141231T230000__IFS-NEMO__hist__2__1__baseline__5km
4: EO.DWD.STAT.HYDROMET_EXTREMES_19900101T000000_20141231T230000__IFS-FESOM__hist__2__1__baseline__5km
5: EO.DWD.STAT.HYDROMET_EXTREMES_19900101T000000_20141231T230000__ICON__hist__2__1__baseline__5km

In [5]: download(data, 0, token)
Downloading ...
```

