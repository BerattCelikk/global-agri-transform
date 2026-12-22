# Third-party data: attribution and licences

This deposit contains processed derivatives of the following openly licensed sources. Licence of the deposit itself: CC BY 4.0
(dataset DOI https://doi.org/10.5281/zenodo.24845973). Third-party terms below continue to apply to the derived values.

## Used to create the files in this deposit

1. **ERA5-Land hourly time series** (all site series in `series/weekly/`, and through them all result tables).
   Dataset "ERA5-Land hourly time-series data from 1950 to present", Copernicus Climate Change Service (C3S) Climate Data Store,
   https://doi.org/10.24381/ee82e357 (DOI checked in DataCite on 2026-12-04). Retrieved 28–29 Nov 2026, variables listed in README.md.
   Required statement: "Contains modified Copernicus Climate Change Service information 2026. Neither the European Commission nor
   ECMWF is responsible for any use that may be made of the Copernicus information or data it contains."
   Reference: Muñoz-Sabater, J. et al. (2021) ERA5-Land: a state-of-the-art global reanalysis dataset for land applications.
   Earth Syst. Sci. Data 13, 4349–4383. https://doi.org/10.5194/essd-13-4349-2021

2. **ERA5-Land orography** (`elevation_m_era5land_orography` in `sites/site_list.csv`; relief in the QGIS maps): ECMWF ERA5-Land
   invariant file `geo_1279l4_0.1x0.1.grib2_v4_unpack.nc` (geopotential / 9.80665), from the ERA5-Land documentation pages
   (confluence.ecmwf.int, attachment 140385202). Same Copernicus/ECMWF terms and statement as (1).

3. **ESA CCI Soil Moisture COMBINED v09.2** (`series/cci_daily/`, CCI result tables). Daily 0.25° files from the CEDA archive,
   catalogue record https://catalogue.ceda.ac.uk/uuid/d4e66299f5054129b8076fb7502949e1 (retrieved 28–29 Nov 2026; five coastal
   cells re-fetched via CEDA OPeNDAP on 29 Nov 2026). Use requires citing the catalogue record and:
   Dorigo, W. et al. (2017) Remote Sens. Environ. 203, 185–215, https://doi.org/10.1016/j.rse.2017.07.001;
   Gruber, A. et al. (2019) Earth Syst. Sci. Data 11, 717–739, https://doi.org/10.5194/essd-11-717-2019.

4. **ESA WorldCover 10 m 2021 v200** — land-cover class of the 60 pre-registered sites (assigned when the site list was made;
   `points_batch1_preregistered.csv`); per-cell class fractions in `sites/turkiye_grid_0p1_static.csv` and the `wc_*` columns of
   `sites/site_list.csv`. Zanaga, D. et al. (2022), https://doi.org/10.5281/zenodo.7254221 (DOI checked in DataCite),
   licence CC BY 4.0.

5. **Natural Earth** 1:10m admin-0 countries, admin-1 states/provinces and lakes; 1:50m admin-0 — country outline,
   **Türkiye province boundaries** and lakes in the maps (fig1_site_map_qgis, fig9_change_maps) and the matplotlib map (fig1_site_map).
   Files `ne_10m_admin_1_states_provinces.geojson`, `ne_10m_admin_0_countries.geojson`, `ne_10m_lakes.geojson`,
   `ne_50m_admin_0_countries.geojson`, downloaded 28–30 Nov 2026 from the Natural Earth repository
   (https://github.com/nvkelso/natural-earth-vector; https://www.naturalearthdata.com). Public domain.

## Used by the authors for site selection or background maps (raw data not distributed in this deposit)

These sources were used outside the analysis code in this deposit. Only derived per-cell statistics are included (item 6).

6. **Copernicus DEM GLO-90** (European Space Agency), https://doi.org/10.5270/ESA-c5d3d65 (Crossref record "Copernicus DEM",
   publisher European Space Agency, checked 2026-12-04). Use: mean elevation per 0.1° cell for the elevation strata of the site
   selection (manuscript Section 2.2), computed 2026-11-28 together with the WorldCover 2021 fractions (item 4) into
   `sites/turkiye_grid_0p1_static.csv` (derived per-cell statistics only) and copied to `sites/site_list.csv`
   (`elev_copdem90_mean_m`, `elev_copdem90_sd_m`, `wc_*`). Elevation used for stratification = Copernicus DEM;
   `elevation_m_era5land_orography` and the map relief = ERA5-Land orography (item 2).
   Required notice: "produced using Copernicus WorldDEM-90 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018
   provided under COPERNICUS by the European Union and ESA; all rights reserved" (wording not verified against a source page here — check it against the Copernicus DEM licence the authors accepted).
7. **WorldClim 2.1**: Fick, S.E. & Hijmans, R.J. (2017) WorldClim 2: new 1-km spatial resolution climate surfaces for global land
   areas. Int. J. Climatol. 37, 4302–4315, https://doi.org/10.1002/joc.5086; data page https://www.worldclim.org/data/worldclim21.html
   (HTTP 200 on 2026-12-04). Use: background climate map in Figure 5c / Figure S3 of the manuscript.
8. **OCHA COD-AB Türkiye** — "Türkiye - Subnational Administrative Boundaries", OCHA Field Information Services Section,
   https://data.humdata.org/dataset/cod-ab-tur (opened in a browser on 2026-12-04; licence CC BY-IGO; source General Command of
   Mapping; time period 01 January 2022 – 16 January 2025). Use: province boundaries in Figure 1a of the manuscript.
   The figures in `figures/` of this deposit were drawn with Natural Earth boundaries instead (item 5).
