import cdsapi, os, traceback
pts = {"KONYA_CROP_p0":(37.60,32.60),"HARRAN_CROP_IRR_p0":(36.95,39.00),"TRAKYA_CROP_p0":(41.25,27.00),"YENICE_FOREST_p0":(41.20,32.35),"TOROS_FOREST_p0":(37.20,31.15),"ARDAHAN_GRASS_p0":(41.05,42.85)}
vars_ = ["2m_temperature","2m_dewpoint_temperature","surface_pressure","total_precipitation","surface_solar_radiation_downwards","volumetric_soil_water_level_1","volumetric_soil_water_level_2","volumetric_soil_water_level_3","volumetric_soil_water_level_4","10m_u_component_of_wind","10m_v_component_of_wind","snowfall","snow_depth"]
out = os.path.expandvars(r"%USERPROFILE%\Documents\VPD_SM_Causal_Turkiye\data\raw\pilot")
os.makedirs(out, exist_ok=True)
c = cdsapi.Client()
for k,(lat,lon) in pts.items():
    f = os.path.join(out, f"{k}_{lat}_{lon}.nc")
    if os.path.exists(f) and os.path.getsize(f) > 0:
        print("SKIP", f, flush=True); continue
    try:
        c.retrieve("reanalysis-era5-land-timeseries", {"variable": vars_, "location": {"longitude": lon, "latitude": lat}, "date": ["1958-01-01/2024-12-31"], "data_format": "netcdf"}).download(f)
        print("OK", f, os.path.getsize(f), flush=True)
    except Exception as e:
        print("ERROR", k, repr(e), flush=True)
        if "licen" in str(e).lower() or "terms" in str(e).lower():
            print("LICENCE ISSUE - stopping", flush=True); break
