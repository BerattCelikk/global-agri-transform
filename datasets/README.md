# GLOBAL AGRI-TRANSFORM - Collected Datasets

Collected for the Erasmus+ KA220-YOU project draft "GLOBAL AGRI-TRANSFORM"
(smart/sustainable agriculture, smart irrigation, soil moisture, climate
adaptation, youth education). All files are stored under this `datasets/`
folder. Access date for all downloads: 2026-12-21 (original set) and
2026-12-22 (additional sets; see `collect_additional_data.py`,
`collect_round2_data.py`, `collect_round3_data.py`,
`collect_round4_data.py`, `collect_round5_data.py` and
`collect_round6_data.py`).

## Folder structure

Datasets kept here are related to GLOBAL AGRI-TRANSFORM: Turkiye, the
Netherlands and the project themes (smart/sustainable agriculture, irrigation,
soil moisture, climate adaptation, rural youth). Datasets removed in the
2026-12-22 cleanup are listed at the end of this file.

- `nasa_power/` - NASA POWER daily agroclimatology (4 locations, 2019-2024)
- `open_meteo/` - ERA5 daily climate, ET0 and soil moisture for 10 Turkish
  and 6 Dutch agricultural locations, 2019-2025
- `knmi/` - KNMI daily weather station data (8 Dutch stations), 2019-2025
- `faostat/` - FAOSTAT bulk normalized CSVs, filtered to Turkiye and Netherlands
- `worldbank/` - World Bank agricultural, irrigation, water and youth indicators
  (Turkiye, Netherlands)
- `eurostat/` - Eurostat crop area and yield, youth NEET (national, NUTS2 and
  urban/rural), digital skills, youth unemployment and farm-manager age
- `zenodo_amersfoort_soiltrees/` - Amersfoort (NL) soil moisture and climate
  sensor data (urban trees, 2021-2022)
- `medwaterice_bafra_turkey/` - Turkiye Bafra Valley (Samsun) rice irrigation
  trials 2019-2021 (MEDWATERICE; CC0)
- `dans_twente_soil_moisture/` - Netherlands Twente profile soil moisture and
  temperature sensor network (selected subset; CC BY 4.0)
- `4tu_autonomous_greenhouse_nl/` - Netherlands Bleiswijk greenhouse
  climate/irrigation data, Autonomous Greenhouse Challenge 2018 (CC0)
- `4tu_greenhouse_drip_irrigation_nl/` - Netherlands greenhouse drip
  irrigation experiment 2016 (CC BY-SA 4.0)
- `zenodo_turkiye_rootzone_soil_moisture/` - Turkiye 66-site weekly root-zone
  soil moisture and climate series 1958-2024 + daily ESA CCI soil moisture
  (CC BY 4.0)
- `zenodo_sensres_turkiye_nl_soil/` - SensRes agricultural soil observations
  and sensor/remote-sensing data for Turkiye and Netherlands (CC BY 4.0)
- `4tu_autonomous_greenhouse_2019_nl/` - Netherlands Bleiswijk greenhouse
  tomato data, Autonomous Greenhouse Challenge 2nd edition 2019-2020 (CC0)
- `zenodo_southeast_anatolia_irrigation/` - Landsat-based irrigated dry-season
  cropping maps for Southeastern Anatolia (GAP), Turkiye, 1990-2018, 30 m
  GeoTIFFs (CC BY 4.0)
- `cbs_nl/` - Statistics Netherlands (CBS): youth (15-27) labour-market
  situation by Dutch region 2005-2025 and agricultural labour force by region
  2000-2026 (CC BY 4.0)
- `open_meteo_cmip6/` - Open-Meteo CMIP6 HighResMIP climate projections for
  Ankara, Konya, Wageningen and Lelystad, 2015-2050, 3 models (mean/max
  temperature and precipitation; CMIP6 data CC BY 4.0). Extension to the other
  12 sites is scripted in `collect_round6_data.py` and was blocked by the
  Open-Meteo daily quota on 2026-12-22 (retry later).
- `zenodo_steropes_turkiye_soil/` - STEROPES soil properties from 213
  agricultural samples at Kocas and Dalaman, Turkiye (CC BY 4.0)
- `zenodo_cliresdairy_aydin_drought/` - CliResDairy drought-risk exposure data
  for Aydin Province, Turkiye: district crop layers, district boundaries and
  3,674 dairy farm points (CC BY 4.0)
- `pdok_brp_nl/` - PDOK/RVO BRP 2025 crop parcels for areas around Wageningen
  and Lelystad (Netherlands; Public Domain Mark 1.0)
- `zenodo_wsap_soil_temperature/` - Projected daily air and soil temperature
  (5-100 cm, 2030/2050/2070/2090, RCP4.5 and RCP8.5) for Siverek and Birecik,
  Southeastern Anatolia, Turkiye (CC BY 4.0)
- `fao_aquastat/` - FAO AQUASTAT irrigation areas by province for Turkiye
  (area equipped/actually irrigated by groundwater, surface water and
  non-conventional sources, ~2008; XLS plus derived CSV)
- `tuik/` - TÜİK youth NEET by age group and sex 2020-2025 and provincial
  labour-force indicators 2023 (XLS plus derived CSV)
- `collect_additional_data.py` - script for the first 2026-12-22 additions
  (Open-Meteo, KNMI, World Bank, Eurostat, Amersfoort)
- `collect_round2_data.py` - script for the round 2 additions (MEDWATERICE
  Bafra, DANS Twente, 4TU greenhouse datasets)
- `collect_round3_data.py` - script for the round 3 additions (Eurostat NUTS2
  youth, Turkiye root-zone soil moisture, SensRes, AGC2)
- `collect_round4_data.py` - script for the round 4 additions (World Bank
  extra indicators, GAP irrigation maps, CBS regional youth)
- `collect_round5_data.py` - script for the round 5 additions (STEROPES soil,
  CliResDairy Aydin, Open-Meteo CMIP6 projections)
- `collect_round6_data.py` - script for the round 6 additions (Eurostat
  urban/rural NEET, CBS agricultural labour, PDOK BRP parcels, W-SAP soil
  temperature projections; CMIP6 other 12 sites ready to resume)
- `usda_bushland/` - not present; USDA Ag Data Commons downloads are blocked by
  an AWS WAF challenge for automated clients (see "Not collected")

## 1. NASA POWER (nasa_power/)

Source: NASA Prediction of Worldwide Energy Resources (POWER), daily
agroclimatology community.
URL: https://power.larc.nasa.gov/
License: open data (NASA POWER data policy).
Files (each ~2192 rows, 2019-01-01 to 2024-12-31, daily):

- `turkey_ankara_daily_2019-2024.csv` (lat 39.93, lon 32.86)
- `turkey_konya_daily_2019-2024.csv`
- `netherlands_wageningen_daily_2019-2024.csv`
- `netherlands_lelystad_daily_2019-2024.csv`

Parameters: T2M, T2M_MAX, T2M_MIN, RH2M, PRECTOTCORR, GWETTOP, GWETROOT,
WS2M, ALLSKY_SFC_SW_DWN. The first 17 lines are metadata; data starts at
line 18. Missing values are -999.

## 2. FAOSTAT (faostat/)

Source: FAO FAOSTAT bulk downloads.
URL: https://www.fao.org/faostat/
License: CC BY-NC-SA 3.0 IGO.
Bulk archives (zip) kept in `QCL/`, `QI/`, `RL/` (QCL.zip 32 MB, QI.zip 15 MB,
RL.zip 2.8 MB). The large normalized bulk CSVs were removed to save space;
re-extract from the zips if needed. Code/flag/area/element lookup CSVs remain.

Filtered files:

- `QCL/qcl_TUR_NLD_selected_crops.csv` (1920 rows) and
  `qcl_TUR_NLD_selected_crops_2000plus.csv` (750 rows, 2000-2024):
  production, area harvested, yield for 10 crops (Wheat, Maize, Tomatoes,
  Potatoes, Barley, Sugar beet, Sunflower seed, Grapes, Apples, Olives)
  for Turkiye and Netherlands.
- `RL/landuse_TUR_NLD_2000plus.csv` (932 rows): land use indicators.
- `QI/prodindices_TUR_NLD_2000plus.csv` (6156 rows): production indices.

## 3. World Bank (worldbank/)

Source: World Bank Open Data API.
URL: https://api.worldbank.org/
License: CC BY 4.0.
Files:

- `wb_agri_indicators_TUR_NLD_2000-2024.csv` (346 rows): arable land (ha),
  cereal yield (kg/ha), fertilizer consumption, freshwater withdrawals
  (% of internal resources), agriculture value added (% GDP), population,
  food production index. Years 2000-2024. Note: this file does not contain
  irrigated land; irrigated area is in the file below and in FAOSTAT RL.
- NEW `wb_irrigation_youth_TUR_NLD_2000-2025.csv` (298 rows): agricultural
  irrigated land (% of agricultural land; TUR/NLD), freshwater withdrawals
  for agriculture (% of total; TUR/NLD), rural population (% of total),
  youth unemployment 15-24 (%), employment in agriculture (% of total),
  individuals using the Internet (% of population). 2000-2025.
- NEW `wb_youth_rural_education_energy_TUR_NLD_2005-2024.csv` (247 rows):
  youth labour force participation 15-24 (%), youth NEET (%), youth 15-24
  employment in agriculture, agriculture value added (% of GDP), tertiary
  enrolment (% gross), government education spending (% of GDP), renewable
  energy consumption (% of final energy). Years vary by indicator: renewable
  energy to 2021, youth agriculture employment to 2016 (NLD) / 2019 (TUR),
  education spending to 2023, most others to 2024. For `JI.EMP.AGRI.YG.ZS`
  the source values are fractions 0-1 (multiply by 100 for percent); the
  `value_note` column states this. Downloaded with `collect_round4_data.py`.

## 4. Eurostat (eurostat/)

Source: Eurostat dissemination API, dataset apro_cpsh1.
URL: https://ec.europa.eu/eurostat/
License: CC BY 4.0.
Files:

- `eurostat_crop_area_yield_NL_TR_2000-2023.csv` (597 rows: 302 NL, 295 TR):
  area (thousand ha) and yield (t/ha, humid) for 10 selected crops,
  2000-2023.
- NEW `eurostat_neet_youth_2015-2025.csv`: young people not in employment,
  education or training (NEET, %), ages 15-24, 15-29, 18-24, by sex, for
  Turkiye, Netherlands and EU27.
- NEW `eurostat_youth_digital_skills_2021-2026.csv`: digital skills of
  persons aged 16-24 and 16-29 (overall, information/communication, content
  creation, safety, problem solving) for Turkiye, Netherlands and EU27.
- NEW `eurostat_youth_unemployment_2015-2025.csv`: youth unemployment rate
  (15-24, % of labour force), total and by sex, for TR, NL and EU27.
- NEW `eurostat_farm_managers_age_NL_EU_2020-2023.csv`: number of holdings
  by age of farm manager for Netherlands and EU27 (Eurostat farm structure
  does not include Turkiye).
- NEW `eurostat_neet_youth_nuts2_TUR_NLD_2014-2025.csv` (3,858 rows;
  edat_lfse_22): NEET rate by NUTS 2 region for 26 TR + 12 NL regions, ages
  15-24, 15-29, 18-29, by sex, 2014-2025.
- NEW `eurostat_youth_unemployment_nuts2_TUR_NLD_2014-2025.csv` (1,290 rows;
  lfst_r_lfu3rt): youth unemployment rate (15-24, %) by NUTS 2 region, by sex,
  2014-2025.
- NEW `eurostat_employment_agri_youth_nuts2_TUR_NLD_2014-2025.csv` (1,711 rows;
  lfst_r_lfe2en2): employed persons (thousand) in agriculture (NACE A) and
  total, ages 15-24 and 15-64, by NUTS 2 region, 2014-2025.
- NEW `eurostat_neet_urbanisation_NL_TR_2014-2025.csv` (2,467 rows;
  edat_lfse_29): NEET rate (%) by degree of urbanisation (cities, towns and
  suburbs, rural areas), sex and 12 age bands (15-34), NL and TR, 2014-2025.
  NL has cities/towns/rural values; TR has only total and a "no response"
  category (Eurostat has no rural split for Turkiye).

Note: the `eurostat_neet_youth_nuts2_*`, `eurostat_youth_unemployment_nuts2_*`
and `eurostat_employment_agri_youth_nuts2_*` files were added in round 3
(reproducible with `collect_round3_data.py`). The urbanisation file was added
in round 6 (`collect_round6_data.py`).

## 5. Open-Meteo ERA5 daily climate, ET0 and soil moisture (open_meteo/)

Source: Open-Meteo Historical Weather API based on ECMWF ERA5/ERA5-Land
reanalysis (Copernicus Climate Change Service).
URL: https://open-meteo.com/
License: Open-Meteo data under CC BY 4.0 (attribution required; free API is
non-commercial); ERA5 data (c) Copernicus Climate Change Service.
Download date: 2026-12-22. Metadata: `open_meteo_locations.json`.
Files: 16 CSVs, each 2557 daily rows (2019-01-01 to 2025-12-31, no missing
values):

- Turkiye (10): Ankara, Konya, Sanliurfa, Adana, Izmir, Antalya, Bursa,
  Kayseri, Diyarbakir, Samsun
- Netherlands (6): Wageningen, Lelystad, Emmeloord, Leeuwarden, Maastricht,
  Naaldwijk

Variables: temperature mean/max/min (C), precipitation (mm), FAO-56
reference evapotranspiration ET0 (mm), soil moisture 0-7 cm, 7-28 cm and
28-100 cm (m3/m3), shortwave radiation (MJ/m2), maximum wind speed (km/h),
relative humidity (%). Directly relevant for smart irrigation, ET0-based
water balance and climate adaptation in the two partner countries. These
are reanalysis (modelled) values, not in-situ sensor measurements.

## 6. KNMI daily weather stations (knmi/)

Source: KNMI open daily station data (etmgeg files).
URL: https://cdn.knmi.nl/knmi/map/page/klimatologie/gegevens/daggegevens/
License: CC BY 4.0 (KNMI open data).
Files: 8 station CSVs (2557 daily rows each, 2019-2025): De Bilt (260),
Lelystad (269), Leeuwarden (270), Groningen (280), Twenthe (290), Rotterdam
(344), Maastricht (380), De Kooy (235).
Standard units: precipitation (mm), temperature mean/min/max (C), relative
humidity (%), reference evapotranspiration Makkink EV24 (mm), global
radiation (MJ/m2), sunshine (h), wind (m/s), cloud cover (octants).
Missing values are NaN (KNMI blanks): Twenthe has 7 missing days in the
period, other stations only occasional missing cloud cover. Directly
relevant for Dutch irrigation/ET and climate analysis.

## 7. Zenodo - Amersfoort soil moisture and climate sensors (zenodo_amersfoort_soiltrees/)

Source: Zenodo record 10.5281/zenodo.7860313 (City of Amersfoort, SCOREwater).
URL: https://zenodo.org/records/7860313
License: CC BY 4.0.
Files: `smart_city_trees_soil_moisture_202304181150.csv` (111,033 rows, 36
sensors, depths 40/80/120 cm, volumetric water content, 2020-12-31 to
2022-12-31) and `smart_city_trees_climate_202304181204.csv` (35,042 rows, 12
sensors, temperature and relative humidity, 2020-2022).
Relevance: real soil-moisture sensor series from the Netherlands; sensors
are installed at urban trees (Schothorst and Stationsgebied, Amersfoort),
not at a crop field. Raw sensor data include outliers (e.g. RH values above
1, minimum temperature -46.85 C); apply quality control before use. Good
Dutch example for teaching sensor data handling.

## 8. MEDWATERICE - Bafra Valley, Turkiye (medwaterice_bafra_turkey/)

Source: University of Milan Dataverse, MEDWATERICE project (PRIMA).
DOIs: 2019 = 10.13130/RD_UNIMI/XJZECJ, 2020 = 10.13130/RD_UNIMI/CAKM7U,
2021 = 10.13130/RD_UNIMI/LLAQ5P.
URL: https://dataverse.unimi.it/dataverse/MEDWATERICE
License: CC0 1.0. Download date: 2026-12-22.
Location: Black Sea Agricultural Research Institute experimental station,
Bafra Valley, Samsun, Turkiye. Seasons: 2019 (15 Jun - 4 Oct), 2020,
2021 (11 Jun - 25 Oct). Rice plots 5x5 m, 3 replicates, 2 varieties in
2019-2020 (Osmancik-97, Rekor CL), 1 variety in 2021 (Rekor CL).

Treatments: CF (continuous flooding), AWD5/AWD10/AWD15 (alternate wetting
and drying with water threshold -5/-10/-15 cm), and drip irrigation at
1.75x and 2.0x pan evaporation (2019-2020). 2021 tested CF and AWD15 only.

Files: per year one Excel workbook per treatment (6 in 2019, 6 in 2020,
2 in 2021), plus experimental layout PDF, variety characteristics PDF and
README with methods. Each workbook has 10-11 sheets: General, Agro-climatic
(daily weather), Soil physico-chemical properties, Soil water content /
Groundwater, Irrigation (daily inflow/outflow, water quality), Other water,
Crop evolution, Yield+product quality, Gas emissions, Management operations.

Check: data sheets are populated (Agro-climatic ~110-140 daily rows; Irrig
~135-170 rows; Yield rows per plot). Some sheets are sparse (soil water,
gas emissions). Workbooks are not tidy tables: read the README and the
General sheet before analysis.

Relevance: directly Turkiye; smart/water-saving irrigation, water
productivity and yield. Fills the main Turkiye irrigation evidence gap.

## 9. DANS - Twente soil moisture and temperature network (dans_twente_soil_moisture/)

Source: DANS Data Station Physical and Technical Sciences (DataverseNL),
University of Twente (ITC).
DOI: 10.17026/dans-znj-wyg5
URL: https://doi.org/10.17026/dans-znj-wyg5
License: CC BY 4.0. Download date: 2026-12-22.
Companion paper: van der Velde et al. (2023), Earth Syst. Sci. Data 15,
1889-1910, doi:10.5194/essd-15-1889-2023.

The full deposit is about 7.0 GB with 874 files: 20 monitoring stations
across the rural Twente region, 15-minute soil moisture and temperature at
5, 10, 20, 40 and 80 cm, raw/processed/calibrated series, quality flags,
photos and field campaign data. Only a selected subset is stored here:

- `ITCSM_01_cd.csv`: calibrated series for station 1, 2008-2020, 15 min,
  5-40 cm (455,904 rows; 80 cm column is empty for this station).
- `ITCSM_01_fg.csv`: quality flags for station 1.
- `ITCSM_Hupsel_cd.csv`: calibrated series for Hupsel, 2017-2020, 5-80 cm
  (140,256 rows, fewer valid measurements).
- `Twente_network_locations.ods`: station coordinates.
- Field campaign files (2015-2017, gravimetric and theta probe) and readme PDF.

File format: CSV with comment lines, then header, units and data. Station 1
files have 18 comment lines: header on line 19, units on line 20, data from
line 21 (read with `pd.read_csv(f, skiprows=20, names=[...])`).
`ITCSM_Hupsel_cd.csv` has 21 comment lines: data starts on line 24
(`skiprows=23`). Missing values are -99.999 (moisture) and -99.9
(temperature). Station 1 check: 5 cm moisture valid 380,186 values, range
0.023-0.628 m3/m3, mean 0.282. Hupsel check: 140,256 rows; 5 cm moisture
valid 106,321 values, range -0.02-0.251 m3/m3, mean 0.030 (negative minimum
likely calibration noise; filter before use). Other stations are available
from the DOI.

Relevance: directly Netherlands; real in-situ soil moisture/temperature
sensor profiles in an agricultural rural region (grassland/maize).

## 10. 4TU - Autonomous Greenhouse Challenge 2018, Bleiswijk (4tu_autonomous_greenhouse_nl/)

Source: 4TU.ResearchData / Wageningen University & Research.
DOI: 10.4121/uuid:e4987a7b-04dd-4c89-9b18-883aad30ba9a
URL: https://data.4tu.nl/articles/dataset/Autonomous_Greenhouse_Challenge_First_Edition_2018_/12717758
License: CC0 1.0. Download date: 2026-12-22.
Content: 4-month cucumber production (cv. Hi Power) in six 96 m2 glasshouse
compartments in Bleiswijk, Netherlands (5 challenge teams and a reference
grower compartment), 2018.

Files (extracted under `data_extracted/`, 40 MB): `meteo.csv` (33,133 rows,
5-minute outside weather), and per compartment `Greenhouse_climate.csv`
(33,133 rows: Tair, RHair, CO2air, humidity deficit, screens, vents,
heating pipes, assimilation light), `Irrigation.csv` (116 records: water,
drain, EC/pH drain), `Production.csv`, `ResourceCalculations.csv`,
`CropManagement.csv`, `vip.csv`, plus `ReadMe.pdf`.

Notes: climate time column `GHtime` is an Excel serial date (43326 =
2018-08-14); meteo time is text M/D/YYYY. Initial rows contain NaN.

Relevance: directly Netherlands; greenhouse climate, irrigation, resource
use and AI control. Strong for controlled-environment / smart agriculture
training examples.

## 11. 4TU - Greenhouse drip irrigation experiment 2016 (4tu_greenhouse_drip_irrigation_nl/)

Source: 4TU.ResearchData / Wageningen Environmental Research.
DOI: 10.4121/50df4b5d-1a0e-4311-b361-cb2b58ff6ef8.v2
URL: https://data.4tu.nl/datasets/50df4b5d-1a0e-4311-b361-cb2b58ff6ef8/2
License: CC BY-SA 4.0. Download date: 2026-12-22.
File: `Greenhouse_data_experiment_drip_irrigation_2016.csv` (2,510 rows,
5-minute, 30-05-2016 to 07-06-2016) and `README.txt`.
Columns: time, global radiation (W/m2), greenhouse temperature (C),
relative humidity (%), irrigation (L/compartment), irrigation time (min),
rainwater intake (L/compartment), drain (L/compartment). Row 1 is the
header, row 2 contains units: read with `skiprows=[1]` in pandas.
Relevance: directly Netherlands; greenhouse drip irrigation, drain and
water balance. Small example dataset.

## 12. Zenodo - Turkiye root-zone soil moisture and atmospheric dryness (zenodo_turkiye_rootzone_soil_moisture/)

Source: Zenodo record 10.5281/zenodo.24845973 (Version 1, 2026-12-04).
URL: https://zenodo.org/records/24845973
License: CC BY 4.0 (third-party terms in NOTES_ATTRIBUTION.md apply to derived
data). Download date: 2026-12-22.
Files: `VPD_RZSM_Turkiye_zenodo_v1.zip` (49.8 MB, extracted to 124 MB, 272
files), plus `README.md`, `COLUMNS.md` (data dictionary) and
`NOTES_ATTRIBUTION.md`.
Content:

- `sites/site_list.csv`: 66 sites (60 analysis + 6 pilot) across Turkiye with
  coordinates, ERA5-Land grid cell, land-cover class, stratum and climate
  means. `sites/turkiye_grid_0p1_static.csv`: 9,200 grid cells.
- `series/weekly/<site_id>.csv`: 66 files, weekly ERA5-Land series 1958-2024
  with T, Td, Tmax, VPD, VPDmax, VPDday, radiation, precipitation, wind,
  soil moisture layers 1-4, root-zone soil moisture (RZSM), snowfall and
  snow depth (anomalies and `_abs` absolute values).
- `series/cci_daily/<site_id>.csv`: 66 files, daily ESA CCI soil moisture
  1978-11-01 to 2024-12-31 with flags and uncertainty.
- `results/` (CSV/JSON tables), `figures/`, `code/`, `preregistration/`.

Check: first weekly file has 3,497 rows (1958-01-05 to 2025-01-05) and 64
missing values; site list is 66 x 24 columns. Relevance: directly Turkiye;
soil moisture, atmospheric dryness and climate adaptation. These are
reanalysis/satellite series (ERA5-Land, ESA CCI), not in-situ loggers.

## 13. Zenodo - SensRes Turkiye and Netherlands soil data (zenodo_sensres_turkiye_nl_soil/)

Source: Zenodo record 10.5281/zenodo.14161809 (SensRes, EJP SOIL project).
URL: https://zenodo.org/records/14161809
License: CC BY 4.0. Download date: 2026-12-22.
Files: `SensRes_Turkey.zip` (4.07 MB, extracted to 120 MB) and
`SensRes_The_Netherlands.zip` (0.3 MB, extracted to 2.8 MB); extracted under
`turkey/` and `nl/`.
Content:

- Turkiye soil observations: five text files (~80 samples each) for
  cihanbeyli, kadinhani, karapinar, karatay and Cum, plus `Tr_Cum.csv`;
  columns include clay, silt, sand, saturation, pH, EC, CaCO3 and SOC.
- Netherlands soil observations: three fields at Plassteeg (11-17 samples
  each) with SOM, clay, SOC, silt and sand.
- Sensor/remote-sensing layers: Sentinel-2 bare-soil bands, drone RGB and
  hyperspectral imagery, EMI/gamma rasters, and field shapefiles.

Relevance: directly Turkiye/Netherlands; soil health and digital soil
mapping for smart/sustainable agriculture. Soil sample files are small and
ready to use; raster layers are large and require GIS tools.

## 14. 4TU - Autonomous Greenhouse Challenge 2019, Bleiswijk (4tu_autonomous_greenhouse_2019_nl/)

Source: 4TU.ResearchData / Wageningen University & Research.
DOI: 10.4121/uuid:88d22c60-21b3-4ea8-90db-20249a5be2a7
URL: https://data.4tu.nl/articles/dataset/Autonomous_Greenhouse_Challenge_Second_Edition_2019_/12764777
License: CC0 1.0. Download date: 2026-12-22.
Files: `AutonomousGreenhouseChallenge_edition2.7z` (8.4 MB, extracted to
99 MB under `data_extracted/`), `ReadMe.pdf`, `Economics.pdf`.
Content: six-month cherry tomato production (cv. Axiany) in six 96 m2
glasshouse compartments (5 teams: AICU, Automatoes, Digilog, IUACAAS,
TheAutomators + Reference grower) in Bleiswijk, Netherlands, 2019-2020.
Per compartment: `GreenhouseClimate.csv` (47,809 rows x 50 cols: Tair,
Rhair, CO2, humidity deficit, vents, screens, lighting, setpoints),
`GrodanSens.csv` (47,809 rows: slab EC, water content WC_slab1/2, slab
temperature), `Resources.csv` (166 rows: heat, electricity, CO2, Irr,
Drain), `Production.csv` (24 rows), `TomQuality.csv`, `LabAnalysis.csv`,
`CropParameters.csv`. `Weather/Weather.csv`: 47,809 rows of 5-minute outside
weather.

Notes: first time column is an Excel serial date (43815 = 2019-12-10;
43981 = 2020-05-24). Extraction on macOS used `tar -xf` (bsdtar reads 7z).
Relevance: directly Netherlands; greenhouse tomato climate, root-zone water
content, irrigation, drain and resource use. Strong for smart agriculture
and controlled-production training.

## 15. Zenodo - Southeastern Anatolia irrigated dry-season cropping maps (zenodo_southeast_anatolia_irrigation/)

Source: Zenodo record 10.5281/zenodo.4287661. Creators: Rufin, Muller,
Schwieder, Pflugmacher and Hostert (2020).
URL: https://zenodo.org/records/4287661
Publication: Journal of Land Use Science, DOI 10.1080/1747423X.2020.1858198.
License: CC BY 4.0. Download date: 2026-12-22.
Files: `gap_dsc.zip` (53.2 MB, checksum/size 55,817,352 bytes), extracted
to five 16-bit GeoTIFFs (72.2 MB): `gap_dsc_fst.tif`, `gap_dsc_yrs.tif`,
`gap_dsc_frq.tif`, `gap_dsc_trd.tif`, `gap_dsc_pvl.tif`; `metadata.json`
(DataCite metadata and full description).
Content and checks (all five rasters: 18,867 x 11,986 pixels, 30 m,
EPSG:3035 ETRS89 / LAEA Europe, 16-bit signed, LZW, NoData 0; zip integrity
OK):

- `gap_dsc_fst.tif`: first year of dry-season cropping (1990-2017);
  10,411,907 non-zero pixels.
- `gap_dsc_yrs.tif`: number of years with dry-season cropping (2-29).
- `gap_dsc_frq.tif`: dry-season cropping frequency, % of years since first
  cultivation (values 4-100; 10,411,907 non-zero pixels).
- `gap_dsc_trd.tif`: five-year dry-season cropping frequency trend magnitude
  (-143 to 139; 7,856,373 non-zero pixels).
- `gap_dsc_pvl.tif`: significance level of the trend (p-values, stored as
  1-1000; 5,614,481 non-zero pixels).

Coverage: Southeastern Anatolia Project (GAP) region (9 provinces, about
10% of Turkey's land area), 1990-2018; maps show all areas with at least two
dry-season cropping cycles in the period. No README file is inside the zip;
the variable definitions are in `metadata.json`.
Relevance: directly Turkiye; irrigation expansion and intensity, Landsat
remote sensing, water use and climate adaptation. Raster products need GIS
or GDAL/rasterio tools to read.

## 16. CBS - Dutch regional youth labour-market and agricultural labour data (cbs_nl/)

Source: Statistics Netherlands (CBS), StatLine open data, table `86444NED`
"Arbeidsmarktsituatie jongeren (15 tot 27 jaar); regio (indeling 2026)".
URL: https://opendata.cbs.nl/statline/#/CBS/nl/dataset/86444NED
API: https://opendata.cbs.nl/ODataApi/odata/86444NED
License: CC BY 4.0 (attribution: Statistics Netherlands / CBS).
Download date: 2026-12-22.
Files: `cbs_youth_15_27_labour_region_2005-2025.csv` (1,197 rows) and
`metadata.json`.
Content: 57 Dutch regions x 21 years (2005-2025): Netherlands total
(`NL01`), 4 landsdelen, 12 provinces (`PV20`-`PV31`) and 40 COROP regions
(`CR01`-`CR40`). Columns:

- `youth_15_27_total`: number of persons aged 15-27 in the region.
- `not_in_education_not_working`: number aged 15-27 who do not follow formal
  education and are not in paid work.
- `not_in_education_not_working_pct`: derived share of the total (this is a
  NEET-like share calculated by us, not an official CBS NEET rate).

Check: 1,197 rows, no duplicates, no missing values; shares range 5.52-16.84%.
For example, Netherlands total 2005: 2,349,400 young persons, 216,400 not in
education/work (9.21%); 2024: 2,683,800 and 240,300 (8.95%). 2025 values are
included as published by CBS. Filters used are in `metadata.json`.
Relevance: directly Netherlands (not Turkiye); regional youth baseline for
WP2, including rural provinces and regions. It does not separate youth in
agriculture and does not measure needs or skills. For Turkiye, use the
Eurostat NUTS 2 tables and World Bank indicators instead.

Second file (round 6): `cbs_agri_labour_region_2000-2026.csv` (4,617 rows =
57 regions x 27 years x 3 sexes) and `metadata_agri_labour.json`, from CBS
table `80784ned` "Landbouw; arbeidskrachten naar regio".
URL: https://opendata.cbs.nl/statline/#/CBS/nl/dataset/80784ned
Regions: Netherlands total, 4 landsdelen, 12 provinces and 40 COROP regions;
sex: total, male, female; years 2000-2026 (2026 provisional). Columns cover
three blocks: `workers_*` (persons), `labour_volume_awu_*` (annual work
units) and `businesses_*` (number of holdings with the stated type of
worker), each for regular/family workers, farm heads, spouses,
contributing family, non-family workers, hired managers, other regular and
irregular workers. Missing values are CBS blanks: irregular workers are not
reported (all empty); spouses/contributing family and irregular work units
are empty in part of the years. Check: 57 regions, no duplicate keys;
Netherlands 2000 total = 280,584 workers, 196,613 annual work units and
97,389 holdings. Relevance: Netherlands agricultural workforce and family
farming structure; useful context for rural youth employment.

## 17. Zenodo - STEROPES Turkiye soil dataset (zenodo_steropes_turkiye_soil/)

Source: Zenodo record 10.5281/zenodo.14137627 (EJP SOIL STEROPES project).
URL: https://zenodo.org/records/14137627
Creators: Koparan, Kivrak, Savas, Tuncay and Kececi. Publication: 2024-11-13.
License: CC BY 4.0. Download date: 2026-12-22.
Files: `STEROPES_TURKIYE_DATASET.xlsx` (original workbook, 37 KB),
`steropes_turkiye_soil_samples.csv` (harmonised, 213 rows x 13 columns) and
`metadata.json`.
Content: two agricultural sites in Turkiye with different climates and
soils:

- Kocas (Konya Closed Basin, about 30 km south-east of Salt Lake; cold
  semi-arid; irrigated corn/wheat rotation): 131 samples.
- Dalaman (south-west Turkiye near the Aegean Sea; hot-summer Mediterranean;
  corn-wheat or wheat-sunflower): 82 samples.

Variables: sand %, silt %, clay %, EC, pH, CaCO3, organic matter (OM),
organic carbon (OC), bulk density, aggregate stability (Agg_Stb) and
moisture. Check: 213 rows, no missing values or duplicates; the original
workbook has two sheets with slightly different column names, harmonised in
the CSV. The workbook only gives percent signs in column labels; units for
EC, pH, bulk density, aggregate stability and moisture are not stated in the
file. Check the source publication before interpreting those columns.
Relevance: directly Turkiye; soil health, texture, organic carbon and
water-related properties for sustainable agriculture. It is a sample set,
not a time series.

## 18. Zenodo - CliResDairy Aydin drought exposure dataset (zenodo_cliresdairy_aydin_drought/)

Source: Zenodo record 10.5281/zenodo.18752450 (CLIMAAX project).
URL: https://zenodo.org/records/18752450
Creators: Cerit, Karaman, Koc, Elif Irem and Demir. Publication: 2026-02-24.
License: CC BY 4.0. Download date: 2026-12-22.
Files: `historical_crop_yields_district_level.zip` (22.3 MB, extracted to
`historical_crop_yields_district_level/` with 12 GeoPackages),
`aydin_districts.gpkg` (17 district boundaries), `dairy_locations.geojson`
(3,674 dairy farm points), `aydin_boundary.geojson` (province boundary),
`aydin_hist_crops_attributes.csv` (152 district-crop records extracted from
the merged GeoPackage), `dairy_locations.csv` (3,674 points) and
`metadata.json`.
Content: agricultural exposure component for a drought risk assessment in
Aydin Province, Turkiye.

- 11 fodder crops (barley, clover, grasses, maize for forage/silage, oats,
  peas, rye grass, sorghum, triticale, vetches, wheat) by 17 districts with
  production area (decare), production (tonnes), yield (kg/decare) and share
  in province/Turkey production.
- 3,674 dairy farm member locations with district, village, latitude and
  longitude.

Check: zip integrity ok; 12 GeoPackages; merged layer has 198 rows, of which
152 have crop attributes (46 empty placeholder rows remain in the GeoPackage
but not in the CSV); dairy file has 3,674 points, of which 24 have no
coordinates in the source GeoJSON.
Notes: the crop layers have no year column; the files give one set of values
per district and crop. Check the source publication for the reference year.
Turkish column names are kept in the CSV. Relevance: directly Turkiye;
drought risk, fodder production and dairy exposure, climate adaptation. It
has no irrigation or time-series measurements.

## 19. Open-Meteo - CMIP6 climate projections 2015-2050 (open_meteo_cmip6/)

Source: Open-Meteo Climate API, based on CMIP6 HighResMIP models downscaled
with ERA5-Land to about 10 km.
URL: https://open-meteo.com/en/docs/climate-api
License: CMIP6 model data under CC BY 4.0 (attribution to CMIP6 and
Open-Meteo required). The free Open-Meteo API is for non-commercial use.
Download date: 2026-12-22.
Models: MRI_AGCM3_2_S (Japan, 20 km), EC_Earth3P_HR (Europe/SMHI, 29 km),
MPI_ESM1_2_XR (Germany, 51 km).
Sites: Ankara and Konya (Turkiye), Wageningen and Lelystad (Netherlands),
using the same requested coordinates as the ERA5 files in `open_meteo/`.
Files:

- `open_meteo_cmip6_daily_TUR_NLD_2015-2050.csv`: 156,328 rows x 7 columns
  (country, location, model, date, daily mean temperature, daily maximum
  temperature, precipitation). No missing values.
- `open_meteo_cmip6_annual_TUR_NLD_2015-2050.csv`: 428 rows with annual mean
  temperature, mean daily maximum temperature, hot days (max >= 30 C),
  total precipitation and dry days (< 1 mm) per site/model/year. No missing
  values.
- `metadata.json`: models, locations, variables, licence and caveats.

Check: 2015-01-01 to 2050-12-31; MRI_AGCM3_2_S and MPI_ESM1_2_XR cover
2015-2050; EC_Earth3P_HR stops at 2049-12-31 (the source has no 2050
values; empty 2050 rows were removed). All three models warm over the period
and hot days increase; projected annual mean temperature is about 0.7 to
1.6 C higher in 2041-2050 than in 2015-2024 depending on site and model.
Notes: HighResMIP models are forced close to RCP8.5; treat absolute values
with care and compare model spread. ET0 and soil moisture were not downloaded
from this API. Relevance: directly Turkiye/Netherlands; climate adaptation
and future irrigation/heat risk scenarios for the four main project sites.

Round 6 extension (2026-12-22): projected daily mean temperature and
precipitation for the other 12 ERA5 sites (Sanliurfa, Adana, Izmir, Antalya,
Bursa, Kayseri, Diyarbakir, Samsun; Emmeloord, Leeuwarden, Maastricht,
Naaldwijk) for 2025-2050 with the same 3 models is coded in
`collect_round6_data.py --only cmip6`. The free Open-Meteo API returned
"Daily API request limit exceeded" on the third model (10,000 calls/day; each
12-site request costs about 1,628 calls). No file was saved for these 12
sites yet; the function saves each model separately and resumes on a later
day.

## 20. PDOK / RVO - BRP 2025 crop parcels, Wageningen and Lelystad areas (pdok_brp_nl/)

Source: Rijksdienst voor Ondernemend Nederland (RVO), Basisregistratie
Gewaspercelen (BRP) 2025 (definitief), reference date 15 May 2025, via PDOK
OGC API Features.
URL: https://api.pdok.nl/rvo/gewaspercelen/ogc/v1
License: Public Domain Mark 1.0 (open data; attribution to RVO and PDOK
recommended). Download date: 2026-12-22.
Files:

- `brp_wageningen_2025.geojson` (2,698 parcels; bbox 5.62-5.72 E, 51.94-52.00 N)
- `brp_lelystad_2025.geojson` (422 parcels; bbox 5.42-5.52 E, 52.47-52.53 N)
- `brp_parcels_wageningen_lelystad_2025.csv` (3,120 rows x 10 columns: site,
  parcel_id, category, crop, crop_code, year, status, centroid_lon,
  centroid_lat, area_m2_approx)
- `metadata.json`

Content: declared agricultural parcels with crop name (Dutch), crop code and
category. Wageningen area: 971 grassland, 487 arable, 1,160 landscape
elements, 75 nature, 5 other/fallow. Lelystad area: 155 grassland, 111 arable,
140 landscape elements, 16 nature.
Check: OGC API cursor paging (limit 1,000); 3 pages for Wageningen and 1 for
Lelystad; all parcels are 2025 definitive. GeoJSON coordinates are WGS84
lon/lat (CRS84). `area_m2_approx` is a local equirectangular approximation
(about 0.1% error); holes are subtracted from the area but not from the
centroid. These are bounding-box subsets, not the whole of the Netherlands.
The WFS service was not used: it has a page limit and dropped some parcels
after CRS reprojection. Relevance: directly Netherlands; field-level crop
types and parcel geometry for smart agriculture and mapping training.

## 21. Zenodo - W-SAP air and soil temperature projections (zenodo_wsap_soil_temperature/)

Source: Zenodo record 10.5281/zenodo.14795916 (Tekkanat, 2025).
URL: https://zenodo.org/records/14795916
License: CC BY 4.0. Download date: 2026-12-22.
Files: original workbooks (`Forecasted_Corrected_Air_Soil_Temperature.xlsx`,
`Station_Information.xlsx`) and exported CSVs:

- `wsap_soil_temperature_daily_2030_2090.csv` (29,200 rows: station, date,
  year, scenario, depth_cm, forecasted and corrected temperature)
- `wsap_air_temperature_daily_2030_2090.csv` (5,840 rows)
- `wsap_stations.csv` (Siverek 17912: 37.7522 N, 39.3291 E, 801 m; Birecik
  17966: 37.0281 N, 37.9638 E, 347 m)
- `metadata.json`

Content: daily air and soil temperature at 5, 10, 20, 50 and 100 cm for 2030,
2050, 2070 and 2090 under RCP4.5 and RCP8.5, from 17 GCMs (MarkSimGCM) and
the STM2 soil model, with bias correction against 2003-2006 observations.
Check: 29,200 soil rows and 5,840 air rows, no missing values; 2 stations, 4
years, 2 scenarios, 5 depths. Notes: only four target years (not a continuous
series); precipitation and radiation are mentioned in the record but are not
in the workbook. Relevance: directly Turkiye (Southeastern Anatolia Project
region, Sanliurfa); future soil temperature for climate adaptation and
irrigation planning.

## 22. FAO AQUASTAT - irrigation areas by province, Turkiye (fao_aquastat/)

Source: FAO AQUASTAT, Global Map of Irrigation Areas, country page for
Turkiye.
URL: https://www.fao.org/aquastat/en/geospatial-information/global-maps-irrigated-areas/irrigation-by-country/country/TUR/index.html
Files: `TUR_gmia.xls` (original) and
`turkey_irrigation_areas_by_province.csv` (82 rows: 81 provinces + Turkiye
total).
License: FAO data; download date 2026-12-22.
Content: area equipped for irrigation (ha) and area actually irrigated (ha)
by province, split by groundwater, surface water and non-conventional sources.
Turkiye total: 5,215,144 ha equipped, 3,415,144 ha actually irrigated.
Relevance: Turkiye irrigation extent and water-source mix; useful for
irrigation potential and water-use context.

## 23. TÜİK - Turkish youth NEET and provincial labour force (tuik/)

Source: Turkish Statistical Institute (TÜİK) Data Portal.
URLs: https://veriportali.tuik.gov.tr (Labour Force Statistics 2025,
NEET by age groups; provincial labour-force indicators 2023)
Files:
- `tuik_neet_youth_age_2020-2025.xls` and derived
  `tuik_neet_youth_age_2020-2025.csv` (54 rows: 3 sexes x 3 age groups x
  6 years).
- `tuik_labour_force_province_2023.xls` and derived
  `tuik_labour_force_province_2023.csv` (82 rows: 81 provinces + Turkiye
  total).
License: TÜİK open data; download date 2026-12-22.
Content: NEET counts and rates for ages 15-24, 15-29 and 15-34 by sex
(2020-2025); provincial labour-force participation, employment and
unemployment rates with 95% confidence intervals (2023).
Relevance: Turkiye-side youth labour-market baseline by age and sex;
regional (NUTS3/province) participation, employment and unemployment.

## 24. Relevance audit after the cleanup (checked 2026-12-22)

All datasets kept in `datasets/` are about Turkiye/Netherlands and the project
themes (smart/sustainable agriculture, irrigation, soil moisture, climate
adaptation, rural youth). Non-TR/NL case studies were moved out (see
"Removed in the 2026-12-22 cleanup" below).

Highly relevant and directly about Turkiye/Netherlands:

- NASA POWER daily climate for Ankara, Konya, Wageningen, Lelystad (2019-2024)
- NEW Open-Meteo ERA5 daily climate + ET0 + soil moisture (10 TR, 6 NL, 2019-2025)
- NEW KNMI daily weather stations (8 NL stations, 2019-2025)
- FAOSTAT crop production, area, yield and land use/irrigated area (TUR, NLD)
- World Bank agricultural, irrigation and rural youth indicators (TUR, NLD)
- NEW World Bank youth labour force participation, youth NEET, youth
  agriculture employment, agriculture value added, tertiary enrolment,
  education spending and renewable energy indicators (TUR, NLD, 2005-2024)
- Eurostat crop area/yield, youth NEET (national, NUTS2 and urban/rural),
  digital skills, youth unemployment and farm managers by age (NL/EU; TR
  where Eurostat covers it; EU27 farm manager age data only for 2020, NL for
  2020 and 2023)
- NEW MEDWATERICE Bafra Valley, Turkiye: rice irrigation trials 2019-2021
  (CF, AWD, drip; water use, water quality, yield)
- NEW DANS Twente, Netherlands: 15-minute soil moisture and temperature
  profiles at 20 rural stations, 2009-2020 (selected subset stored)
- NEW 4TU Bleiswijk, Netherlands: greenhouse climate/irrigation/production
  data from the 2018 Autonomous Greenhouse Challenge (CC0)
- NEW 4TU greenhouse drip irrigation experiment 2016 (Netherlands)
- NEW Eurostat NUTS 2 regional youth NEET, youth unemployment and youth
  employment in agriculture (26 TR + 12 NL regions, 2014-2025)
- NEW Zenodo Turkiye root-zone soil moisture and climate series (66 sites,
  1958-2024) + daily ESA CCI soil moisture (1978-2024)
- NEW SensRes Turkiye and Netherlands agricultural soil observations and
  remote-sensing/sensor layers
- NEW 4TU Autonomous Greenhouse Challenge 2019-2020, Bleiswijk (Netherlands,
  greenhouse tomato with slab water content and irrigation/drain)
- NEW Zenodo Landsat maps of irrigated dry-season cropping in Southeastern
  Anatolia (GAP), Turkiye, 1990-2018, 30 m GeoTIFFs
- NEW CBS youth (15-27) labour-market situation by Dutch region (country,
  landsdelen, provinces, 40 COROP regions), 2005-2025
- NEW CBS agricultural labour force by Dutch region and sex, 2000-2026
- NEW STEROPES Turkiye soil properties: 213 samples at Kocas (Konya Basin)
  and Dalaman (texture, pH, EC, CaCO3, organic matter/carbon, bulk density)
- NEW CliResDairy Aydin (Turkiye) drought exposure: 11 fodder crops by 17
  districts, district boundaries and 3,674 dairy farm points
- NEW Open-Meteo CMIP6 projections (Ankara, Konya, Wageningen, Lelystad;
  2015-2050; 3 models; temperature and precipitation)
- Amersfoort soil moisture sensors (NL; urban trees, not agriculture; useful
  sensor-data teaching example)
- NEW PDOK/RVO BRP 2025 crop parcels for Wageningen and Lelystad areas
  (Netherlands; field-level crop types and geometry)
- NEW Zenodo W-SAP projected daily air and soil temperature (2030, 2050, 2070,
  2090; RCP4.5 and RCP8.5) for Siverek and Birecik, Turkiye

Not collected / remaining gaps:

- Turkiye: no open continuous in-situ soil-moisture logger series from farm
  fields was found. Available instead: MEDWATERICE Bafra farm-scale
  irrigation/soil/yield trials (2019-2021; CC0), the 66-site root-zone soil
  moisture and atmospheric dryness series (ERA5-Land + ESA CCI; 1958-2024)
  and the GAP 30 m irrigation maps for Southeastern Anatolia (1990-2018).
  The Turkish State Meteorological Service (MGM/TSMS) has operated soil
  moisture sensors (CS615/CS616, 20 cm, 10-minute) at about 149-200 stations
  since 2007, but these data are not openly downloadable.
- Netherlands: DANS Twente covers in-situ soil moisture/temperature profiles
  at 20 rural stations (2009-2020; selected subset stored, full 7 GB at DOI);
  greenhouse and root-zone data are in 4TU AGC 2018, AGC 2019 and drip
  irrigation 2016. Open-Meteo/KNMI cover climate and ET0. CBS adds regional
  youth labour-market data (2005-2025) and agricultural labour (2000-2026);
  PDOK BRP adds 2025 field-level crop parcels for two project areas.
- Climate scenarios: CMIP6 projections cover the 4 main sites (Ankara, Konya,
  Wageningen, Lelystad), 3 models and 2015-2050. The extension to the other 12
  ERA5 locations (2025-2050, mean temperature and precipitation) is scripted
  in `collect_round6_data.py`, but the free Open-Meteo daily quota stopped it
  on 2026-12-22 after 2 of 3 models; rerun on a later day (the script resumes
  per model). Four further CMIP6 HighResMIP models available in the API were
  not downloaded (quota).
- Turkiye soil/drought additions: STEROPES gives 213 soil samples; CliResDairy
  gives Aydin crop/dairy exposure without a year column. Neither fills the
  in-situ soil-moisture logger gap.
- Youth needs data (surveys, focus groups, interviews) must be collected by
  the partners in WP2; Eurostat/World Bank indicators, the NUTS-2 regional
  tables and the CBS regional youth table give only a desk baseline.
- TUIK SDMX API returned 401 Unauthorized for automated access; Turkish
  official statistics were not pulled from TUIK directly.
- KNMI ECAD soil water content dataset (DOI 10.21944/phk8-at71, CC BY 4.0,
  daily soil water content at 5,758 European weather stations) was not
  downloaded: the KNMI Open Data API requires a free API key (registration
  at developer.dataplatform.knmi.nl).
- ISMN (International Soil Moisture Network) in-situ station data need free
  registration at ismn.earth; automated download without an account failed.
- IrrEM eastern Mediterranean irrigation maps (Zenodo 10.5281/zenodo.17574601,
  CC BY 4.0, 2000-2025) were not downloaded: 8.1 GB total (final yearly
  images alone 363 MB zipped). The GAP maps cover Turkiye's main irrigation
  region for 1990-2018 at 30 m.
- USDA Bushland and Mendeley links remain blocked; CY-Bench is too large.

## Analysis

A combined climate + agriculture analysis notebook is provided at the project root:
`analysis_combined.ipynb` (executed, with plots and saved outputs). It loads NASA
POWER daily series for the 4 locations, aggregates them to country-level annual
climate indicators, and merges them with the FAOSTAT production series for
Turkiye and Netherlands (2019-2024 overlap). Cleaned outputs are written to
`analysis_outputs/`:

- `annual_climate_TUR_NLD_2019-2024.csv` (country, year, temperature,
  precipitation, soil wetness, solar)
- `faostat_climate_merged.csv` (crop production joined with annual climate)

## Not collected (attempts failed or skipped)

- USDA Bushland ET/water-balance datasets: automated download is blocked by an
  AWS WAF challenge (HTTP 202, x-amzn-waf-action: challenge) on
  agdatacommons.nal.usda.gov. Direct "Download all" links (article ids
  24855957 maize, 24856020 alfalfa, 24856260 sunflower, 24856248 winter
  wheat, 24856599 soybean) must be fetched in a browser. Not replaced by
  foreign case studies; evapotranspiration is covered by Open-Meteo ERA5 ET0
  and KNMI EV24 (model/station data, not in-situ ET).
- Mendeley smart-irrigation datasets: server error (502) on the original URL
  and no stable unauthenticated bulk-download URL. Candidate records include
  10.17632/67gkrzbwrr.1 (irrigation, Iraq) and 10.17632/33cngpcrmx.3
  (tomato irrigation). Soil moisture is covered by DANS Twente, Open-Meteo
  and the Turkiye root-zone/CCI series instead.
- CY-Bench (Zenodo): 14.4 GB, skipped (too large).
- IrrEM eastern Mediterranean irrigation maps (Zenodo 17574601): see the
  candidate list below (8.1 GB total; only the GAP maps, 55.8 MB, were
  downloaded).

Additional candidates found online but not downloaded (2026-12-22):
- IrrEM eastern Mediterranean irrigation maps (Zenodo 17574601): 8.1 GB
  total, 30 m, 2000-2025; too large. The GAP subset (55.8 MB) is kept.
- ESA CCI Soil Moisture v9.2: global daily, 0.25 deg, 2002-2024; about 15 GB.
  Only Turkiye/Netherlands subsets would be needed; not downloaded.
- Copernicus Soil Water Index: global daily, 0.1 deg, 2007-present; large and
  account-gated.
- CORINE Land Cover 2018 (Copernicus): 100 m raster, Europe, 125 MB; could be
  added later for crop/land-use context.
- ISMN soil moisture (global, in-situ): free but requires registration.
- KNMI ECAD soil water content (CC BY 4.0): European daily soil moisture from
  weather observations; requires a free KNMI API key.
- Cabauw 10-minute soil moisture (Netherlands, KNMI, CC BY 4.0): available via
  data.overheid.nl; not downloaded.
- TÜİK agricultural employment by sector and NEET by NUTS1: available on the
  TÜİK Data Portal; only national NEET and provincial labour-force indicators
  were downloaded here.

These gaps are partly covered by the soil-moisture and ET datasets kept above
(Open-Meteo ET0, KNMI EV24, DANS Twente, Turkiye root-zone/CCI series).

## Removed in the 2026-12-22 cleanup

These datasets were about other countries or generic simulations, not
Turkiye/Netherlands or the direct project topics. They were removed from the
project on 2026-12-22 and moved to the macOS Trash as
`arsiv_alakasiz_20261222_180857` (restore from Trash if needed):

- `zenodo_agridatavalue` - AgriDataValue Pilot 18 (location not stated in record)
- `zenodo_gallipoli` - Gallipoli precision-irrigation soil moisture (Italy)
- `zenodo_arta` - Arta 10-minute soil moisture (Greece)
- `zenodo_radet_et` - RADET evapotranspiration time series (global flux sites)
- `zenodo_biscrop` - BisCrop greenhouse tomato (Algeria)
- `zenodo_greenhouse_tomato_mobile` - greenhouse tomato (Colombia)
- `zenodo_greenhouse_simulation` - synthetic tomato greenhouse simulation
- `zenodo_uav_maize` - UAV maize subset (location not stated in record)
- `zenodo_clienfarms_survey` - farmer survey in BE, FR, DE, IE, CH (no TR/NL)
