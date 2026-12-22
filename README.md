# global-agri-transform — Veri Kataloğu

Türkiye ve Hollanda tarım-iklim verilerini içeren **331 CSV** dosyasının kataloğu. Dosyalar `datasets/` ve `analysis_outputs/` altında, veri seti ailesine göre klasörlenmiştir. Her bölümde dosya kalıbı ve Türkçe açıklama yer alır.

## İçindekiler

- [Analiz Çıktıları](#analiz-ciktilari)
- [4TU Otonom Sera 2019 — Hollanda](#4tu-otonom-sera-2019)
- [4TU Otonom Sera — Hollanda](#4tu-otonom-sera)
- [Sera Damla Sulama Deneyi 2016](#sera-damla-sulama-2016)
- [CBS Hollanda İstatistik](#cbs-nl)
- [DANS Twente Toprak Nemi](#dans-twente)
- [Eurostat](#eurostat)
- [FAO AQUASTAT](#fao-aquastat)
- [FAOSTAT](#faostat)
- [KNMI Hollanda Meteoroloji](#knmi)
- [NASA POWER](#nasa-power)
- [Open-Meteo](#open-meteo)
- [Open-Meteo CMIP6 İklim Projeksiyonları](#open-meteo-cmip6)
- [Our World in Data](#ourworldindata)
- [PDOK BRP Hollanda Parselleri](#pdok-brp)
- [TÜİK](#tuik)
- [World Bank](#worldbank)
- [Zenodo Amersfoort Akıllı Şehir Ağaçları](#zenodo-amersfoort)
- [Zenodo ClireS Dairy Aydın Kuraklık](#zenodo-cliresdairy)
- [Zenodo SensRes Türkiye-Hollanda Toprak](#zenodo-sensres)
- [Zenodo Steropes Türkiye Toprak](#zenodo-steropes)
- [Zenodo Türkiye Kök Bölgesi Toprak Nemi / VPD-RZSM](#zenodo-vpd-rzsm)
- [Zenodo WSAP Toprak Sıcaklığı](#zenodo-wsap)

---

## Analiz Çıktıları

<a id="analiz-ciktilari"></a>

Hesaplamalardan üretilen özet tablolar.

| Dosya | Açıklama |
|---|---|
| `analysis_outputs/annual_climate_TUR_NLD_2019-2024.csv` | Türkiye ve Hollanda için 2019-2024 yıllık iklim özeti: ortalama/maks/min sıcaklık, bağıl nem, toplam yağış, üst ve kök bölgesi toprak nemi, güneş radyasyonu (13 satır). |
| `analysis_outputs/faostat_climate_merged.csv` | FAOSTAT ürün verileri (ekilen alan, üretim, verim) ile iklim değişkenlerinin birleştirilmiş tablosu, Türkiye/Hollanda (251 satır). |

## 4TU Otonom Sera 2019 — Hollanda

<a id="4tu-otonom-sera-2019"></a>

Hollanda 2019 otonom sera yarışması verileri. 6 takım (AICU, Automatoes, Digilog, IUACAAS, Reference, TheAutomators) + dış hava. Her takım için aynı 7 dosya tipi.

| Dosya (kalıp) | Açıklama |
|---|---|
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/<Takım>/GreenhouseClimate.csv` | Sera iklimi zaman serisi (CO2, sıcaklık, nem, havalandırma, sulama) — 6 takım × 47.810 satır. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/<Takım>/GrodanSens.csv` | Grodan slab sensörleri (EC, su içeriği, slab sıcaklığı) — 6 takım × 47.810 satır. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Weather/Weather.csv` | Dış hava koşulları (sıcaklık, nem, radyasyon, yağış, rüzgar) zaman serisi (47.810 satır). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/<Takım>/CropParameters.csv` | Bitki gelişim parametreleri (gövde uzunluğu, kalınlık, salkım sayısı, bitki yoğunluğu) — 6 takım × 24 satır. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/<Takım>/Production.csv` | Üretim/harvest (sınıf A/B meyve sayısı ve ağırlığı, salkım gelişimi) — 6 takım × 24-25 satır. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/<Takım>/Resources.csv` | Kaynak tüketimi (ısı, elektrik, CO2, sulama, drenaj) — 6 takım × 167 satır. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/<Takım>/LabAnalysis.csv` | Sulama suyu ve drenaj suyu lab analizleri (pH, EC, besin elementleri) — 6 takım × 11 satır. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/<Takım>/TomQuality.csv` | Domates kalite ölçümü (tat, TSS, asit, su, ısırma, ağırlık, DMC) — 6 takım × 9 satır. |

## 4TU Otonom Sera — Hollanda

<a id="4tu-otonom-sera"></a>

Otonom sera denemesi verileri. 6 takım (AiCU, Croperators, DeepGreens, Reference(Growers), Sonoma, iGrow) + dış meteo.

| Dosya (kalıp) | Açıklama |
|---|---|
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/<Takım>/Greenhouse_climate.csv` | Sera iklimi (CO2, sıcaklık, nem, havalandırma, ısıtma) zaman serisi — 6 takım × 33.134 satır. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/<Takım>/vip.csv` | VIP (kontrol) sinyalleri zaman serisi — 6 takım × 33.134 satır. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/meteo.csv` | Dış meteoroloji (mutlak nem, global radyasyon, PAR, yağış, sıcaklık, rüzgar) (33.134 satır). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/<Takım>/CropManagement.csv` | Bitki yönetimi (meyve büyümesi, yaprak oluşumu, budama, gövde uzaması, haftalar) — 6 takım × 17 satır. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/<Takım>/Irrigation.csv` | Sulama kayıtları (EC, drenaj, pH, su miktarı) — 6 takım × 117 satır. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/<Takım>/Production.csv` | Kümülatif üretim (sınıf A/B sayı ve ağırlık, üretim değeri) — 6 takım × 117 satır. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/<Takım>/ResourceCalculations.csv` | Kaynak hesaplamaları (CO2 dozajı, lamba elektriği, ısıtma enerjisi, işçilik, net su) — 6 takım × 117 satır. |

## Sera Damla Sulama Deneyi 2016

<a id="sera-damla-sulama-2016"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/4tu_greenhouse_drip_irrigation_nl/Greenhouse_data_experiment_drip_irrigation_2016.csv` | 2016 damla sulama deneyi sera verisi: zaman, global radyasyon, sera sıcaklığı, nem, sulama, yağmur suyu, drenaj (2.511 satır). |

## CBS Hollanda İstatistik

<a id="cbs-nl"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/cbs_nl/cbs_agri_labour_region_2000-2026.csv` | CBS: Hollanda tarım işgücü (bölge, cinsiyet, düzenli/ailə işçileri, AWU iş hacmi, işletme sayıları) 2000-2026 (4.618 satır). |
| `datasets/cbs_nl/cbs_youth_15_27_labour_region_2005-2025.csv` | CBS: 15-27 yaş genç nüfusun eğitim/istihdam durumu (bölge) 2005-2025 (1.198 satır). |

## DANS Twente Toprak Nemi

<a id="dans-twente"></a>

Twente bölgesi toprak nemi gözlem serileri (ITC, University of Twente).

| Dosya | Açıklama |
|---|---|
| `datasets/dans_twente_soil_moisture/ITCSM_01_cd.csv` | Toprak nemi gözlem serisi (istasyon/bölge bazlı) (455.924 satır). |
| `datasets/dans_twente_soil_moisture/ITCSM_01_fg.csv` | Toprak nemi gözlem serisi (istasyon/bölge bazlı) (455.951 satır). |
| `datasets/dans_twente_soil_moisture/ITCSM_Hupsel_cd.csv` | Toprak nemi gözlem serisi (istasyon/bölge bazlı) (140.279 satır). |

## Eurostat

<a id="eurostat"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/eurostat/eurostat_crop_area_yield_NL_TR_2000-2023.csv` | Türkiye ve Hollanda için ürün bazlı ekim/harvest alanı ve verim (2000-2023) (598 satır). |
| `datasets/eurostat/eurostat_employment_agri_youth_nuts2_TUR_NLD_2014-2025.csv` | 15-24 yaş tarım istihdamı (NUTS2 bölge) 2014-2025 (1.712 satır). |
| `datasets/eurostat/eurostat_farm_managers_age_NL_EU_2020-2023.csv` | Çiftlik yöneticilerinin yaş/cinsiyet/ekonomik büyüklük/alan dağılımı (NL ve EU) 2020-2023 (25 satır). |
| `datasets/eurostat/eurostat_irrigable_irrigated_area_2005-2023.csv` | Sulanabilir ve sulanan tarım alanı (ülke) 2005-2023 (995 satır). |
| `datasets/eurostat/eurostat_neet_urbanisation_NL_TR_2014-2025.csv` | NEET oranları (kentleşme derecesi) 2014-2025 (2.468 satır). |
| `datasets/eurostat/eurostat_neet_youth_2015-2025.csv` | NEET genç oranları (cinsiyet/yaş) 2015-2025 (298 satır). |
| `datasets/eurostat/eurostat_neet_youth_nuts2_TUR_NLD_2014-2025.csv` | NEET genç oranları (NUTS2 bölge) 2014-2025 (3.859 satır). |
| `datasets/eurostat/eurostat_youth_digital_skills_2021-2026.csv` | 16-24 yaş dijital beceri düzeyleri 2021-2026 (144 satır). |
| `datasets/eurostat/eurostat_youth_unemployment_2015-2025.csv` | Genç işsizlik (cinsiyet/yaş) 2015-2025 (100 satır). |
| `datasets/eurostat/eurostat_youth_unemployment_nuts2_TUR_NLD_2014-2025.csv` | Genç işsizlik (NUTS2 bölge, eğitim düzeyi) 2014-2025 (1.291 satır). |

## FAO AQUASTAT

<a id="fao-aquastat"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/fao_aquastat/turkey_irrigation_areas_by_province.csv` | FAO AQUASTAT: Türkiye illeri sulama alanları (donatılmış, yeraltı/yüzey suyu, fiilen sulanan) hektar (83 satır). |

## FAOSTAT

<a id="faostat"></a>

| Dosya (kalıp) | Açıklama |
|---|---|
| `datasets/faostat/*/*_E_AreaCodes.csv` | Referans kod tablosu: ülke/alan kodları (QCL, QI, RL) (3 dosya). |
| `datasets/faostat/*/*_E_Elements.csv` | Referans kod tablosu: element (ölçüm türü) kodları ve adları (3 dosya). |
| `datasets/faostat/*/*_E_Flags.csv` | Referans kod tablosu: bayrak (veri kalitesi) kodları ve açıklamaları (3 dosya). |
| `datasets/faostat/*/*_E_ItemCodes.csv` | Referans kod tablosu: ürün/kalem kodları (3 dosya). |
| `datasets/faostat/QCL/qcl_TUR_NLD_selected_crops.csv` | FAOSTAT QCL: Türkiye ve Hollanda seçilmiş ürünler için alan/üretim/verim (1961-) (1.921 satır). |
| `datasets/faostat/QCL/qcl_TUR_NLD_selected_crops_2000plus.csv` | FAOSTAT QCL: Türkiye ve Hollanda seçilmiş ürünler için alan/üretim/verim (2000+) (751 satır). |
| `datasets/faostat/QI/prodindices_TUR_NLD_2000plus.csv` | FAOSTAT QI: Üretim endeksleri (Türkiye/Hollanda, 2000+) (6.157 satır). |
| `datasets/faostat/RL/landuse_TUR_NLD_2000plus.csv` | FAOSTAT RL: Arazi kullanım (ülke alanı, tarım alanı vb.) Türkiye/Hollanda 2000+ (933 satır). |

## KNMI Hollanda Meteoroloji

<a id="knmi"></a>

| Dosya (kalıp) | Açıklama |
|---|---|
| `datasets/knmi/knmi_*_daily_2019-2025.csv` | KNMI: 8 istasyon (de Kooy, de Bilt, Lelystad, Leeuwarden, Groningen, Twenthe, Rotterdam, Maastricht) günlük meteoroloji (yağış, sıcaklık, nem, ET, radyasyon, güneşlenme, rüzgar, bulut) 2019-2025 (8 dosya × 2.558 satır). |

## NASA POWER

<a id="nasa-power"></a>

| Dosya (kalıp) | Açıklama |
|---|---|
| `datasets/nasa_power/*_daily_2019-2024.csv` | NASA POWER: 4 konum (Lelystad, Wageningen, Ankara, Konya) günlük agro-meteoroloji (sıcaklık, yağış, nem, radyasyon, rüzgar) 2019-2024 (4 dosya × 2.210 satır). |

## Open-Meteo

<a id="open-meteo"></a>

| Dosya (kalıp) | Açıklama |
|---|---|
| `datasets/open_meteo/*_daily_2019-2025.csv` | Open-Meteo: 16 konum (6 NL + 10 TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025 (16 dosya × 2.558 satır). |

## Open-Meteo CMIP6 İklim Projeksiyonları

<a id="open-meteo-cmip6"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/open_meteo_cmip6/open_meteo_cmip6_annual_TUR_NLD_2015-2050.csv` | Türkiye/Hollanda yıllık iklim projeksiyonu (2015-2050): sıcaklık, sıcak günler, yağış, kurak gün (429 satır). |
| `datasets/open_meteo_cmip6/open_meteo_cmip6_daily_TUR_NLD_2015-2050.csv` | Türkiye/Hollanda günlük iklim projeksiyonu (2015-2050): sıcaklık, yağış (156.329 satır). |

## Our World in Data

<a id="ourworldindata"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/ourworldindata/owid_agricultural-water-withdrawals_TUR_NLD.csv` | Tarımsal su çekimi (Türkiye/Hollanda, yıllık) (66 satır). |
| `datasets/ourworldindata/owid_crop_yields_TUR_NLD.csv` | Ürün verimleri (Türkiye/Hollanda, tarihsel) (133 satır). |
| `datasets/ourworldindata/owid_fertilizer-use-per-hectare-of-cropland_TUR_NLD.csv` | Hektar başına gübre kullanımı (Türkiye/Hollanda) (129 satır). |
| `datasets/ourworldindata/owid_share-of-land-area-used-for-agriculture_TUR_NLD.csv` | Tarım için kullanılan arazi payı (Türkiye/Hollanda) (127 satır). |
| `datasets/ourworldindata/owid_value-of-agricultural-production_TUR_NLD.csv` | Tarımsal üretim değeri (Türkiye/Hollanda) (69 satır). |

## PDOK BRP Hollanda Parselleri

<a id="pdok-brp"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/pdok_brp_nl/brp_parcels_wageningen_lelystad_2025.csv` | PDOK BRP: Wageningen ve Lelystad çevresi tarla parselleri (parcel_id, kategori, ürün, yıl, durum, merkez koordinat, alan) 2025 (3.121 satır). |

## TÜİK

<a id="tuik"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/tuik/tuik_labour_force_province_2023.csv` | TÜİK: İl bazında işgücü (katılım, istihdam, işsizlik oranları) 2023 (83 satır). |
| `datasets/tuik/tuik_neet_youth_age_2020-2025.csv` | TÜİK: Genç NEET oranları (cinsiyet/yaş grubu) 2020-2025 (55 satır). |

## World Bank

<a id="worldbank"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/worldbank/wb_agri_employment_share_TUR_NLD_2000-2025.csv` | World Bank: Tarımsal istihdam payı (Türkiye/Hollanda) 2000-2025 (53 satır). |
| `datasets/worldbank/wb_agri_indicators_TUR_NLD_2000-2024.csv` | World Bank: Tarım göstergeleri (işlenebilir arazi vb.) Türkiye/Hollanda 2000-2024 (347 satır). |
| `datasets/worldbank/wb_irrigation_youth_TUR_NLD_2000-2025.csv` | World Bank: Sulanan tarım alanı payı ve gençlik göstergeleri Türkiye/Hollanda 2000-2025 (299 satır). |
| `datasets/worldbank/wb_youth_rural_education_energy_TUR_NLD_2005-2024.csv` | World Bank: Genç/rural eğitim ve enerji göstergeleri Türkiye/Hollanda 2005-2024 (248 satır). |

## Zenodo Amersfoort Akıllı Şehir Ağaçları

<a id="zenodo-amersfoort"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/zenodo_amersfoort_soiltrees/smart_city_trees_climate_202304181204.csv` | Amersfoort akıllı şehir ağaçları: ağaç konumlarında iklim sensörleri (nem, sıcaklık) zaman serisi (35.043 satır). |
| `datasets/zenodo_amersfoort_soiltrees/smart_city_trees_soil_moisture_202304181150.csv` | Amersfoort akıllı şehir ağaçları: ağaç kök bölgesinde toprak nemi (VWC, derinlik) zaman serisi (111.034 satır). |

## Zenodo ClireS Dairy Aydın Kuraklık

<a id="zenodo-cliresdairy"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/zenodo_cliresdairy_aydin_drought/aydin_hist_crops_attributes.csv` | Aydın ili ilçe/ürün bazlı üretim özellikleri (alan, miktar, verim, paylar) (153 satır). |
| `datasets/zenodo_cliresdairy_aydin_drought/dairy_locations.csv` | Aydın ili süt çiftliği konumları (ilçe, köy, enlem/boylam) (3.675 satır). |

## Zenodo SensRes Türkiye-Hollanda Toprak

<a id="zenodo-sensres"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/zenodo_sensres_turkiye_nl_soil/turkey/soil_observations/Tr_Cum.csv` | Türkiye toprak gözlemleri (kil, silt, kum, doygunluk, pH, EC, CaCO3, SOC) nokta bazlı (81 satır). |

## Zenodo Steropes Türkiye Toprak

<a id="zenodo-steropes"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/zenodo_steropes_turkiye_soil/steropes_turkiye_soil_samples.csv` | Steropes: Türkiye toprak örnekleri (kum/silt/kil, EC, pH, CaCO3, organik madde/karbon, hacim ağırlığı, agregat stabilitesi, nem) (214 satır). |

## Zenodo Türkiye Kök Bölgesi Toprak Nemi / VPD-RZSM

<a id="zenodo-vpd-rzsm"></a>

Türkiye için CCI/ERA5 tabanlı VPD–kök bölgesi toprak nemi analizi (Zenodo yayımlanmış veri seti). Alt klasörler: `sites/`, `series/`, `results/`, `preregistration/`.

| Dosya (kalıp) | Açıklama |
|---|---|
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/sites/site_list.csv` | Çalışma noktaları listesi (60 nokta). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/sites/turkiye_grid_0p1_static.csv` | Türkiye 0.1° grid statik özellikleri (arazi örtüsü vb.). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/preregistration/points_batch1_preregistered.csv` | Ön kayıt: 60 noktalık batch-1 listesi (nokta_id, enlem, boylam, arazi örtüsü, stratum) (61 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/*.csv` | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi, 1978-2024 (66 dosya × ~16.864 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/*.csv` | Haftalık birleştirilmiş seri (VPD + kök bölgesi toprak nemi), 1978-2024 (66 dosya). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/H6_period_dml.csv` | H6: dönemsel (tarihsel vs güncel) DML sonuçları (1.201 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/H6_point_deltas.csv` | H6: nokta bazlı delta (tarihsel vs güncel) sonuçları (601 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/H6_summary.csv` | H6: özet istatistikler (medyan, çeyrekler, testler) (81 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/H6_vpd_change.csv` | H6: VPD değişim özeti (sd anomalisi, ortalama VPD) (61 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/NUMBERS.csv` | Makale sayısal sonuçlarının anahtar değerleri (N001...) (251 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/batch1_dml_E1B.csv` | Batch-1 DML sonuçları (E1B spesifikasyonu) (1.801 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_coverage.csv` | CCI veri kapsama raporu (nokta bazlı) (67 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_coverage_coastal5.csv` | CCI veri kapsama raporu (sahil 5km alt kümesi) (6 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_coverage_prereg_run.csv` | CCI veri kapsama raporu (ön kayıt çalıştırması) (67 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_dml_E1B.csv` | CCI tabanlı DML sonuçları (E1B) (5.761 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_dml_E1B_coastal5.csv` | CCI DML sonuçları (sahil 5km alt kümesi) (271 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_dml_E1B_prereg_run.csv` | CCI DML sonuçları (ön kayıt çalıştırması) (5.491 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_sample_check.csv` | CCI örnek kontrol sonuçları (farklı örnekler/spesifikasyonlar) (7.681 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/climate_lc_model.csv` | İklim/arazi örtüsü modeli katsayıları (WLS) (101 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/climate_lc_model_inputs.csv` | İklim/arazi örtüsü modeli girdileri (nokta bazlı) (301 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/fig8_annual_median_anomalies.csv` | Şekil 8: yıllık medyan anomaliler (VPD, RZSM) (68 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/literature_comparison.csv` | Literatür karşılaştırma tablosu (25 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_descriptives.csv` | Pilot: tanımlayıcı istatistikler (site bazlı) (31 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_dml_E1B.csv` | Pilot: DML sonuçları (E1B) — tanısal (181 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_dml_sensitivity_future_forcing.csv` | Pilot: gelecek zorlama duyarlılık analizi (145 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_dml_theta.csv` | Pilot: theta tahminleri — tanısal (61 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_inventory.csv` | Pilot: veri envanteri (saatlik kayıtlar) (7 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_pcmciplus_links.csv` | Pilot: PCMCI+ nedensel bağlantılar (151 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_vpd_qc.csv` | Pilot: VPD kalite kontrol özeti (7 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/posthoc_magnitude_dry_summer.csv` | Post-hoc: kurak yaz büyüklük analizi (61 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/posthoc_sensitivity_CH.csv` | Post-hoc: CH duyarlılık analizi (121 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/practical_magnitude_sites.csv` | Pratik büyüklük: site bazlı sonuçlar (61 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/practical_magnitude_summary.csv` | Pratik büyüklük: özet (73 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/sens_ch_sites.csv` | CH duyarlılık: site bazlı (241 satır). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/sens_ch_summary.csv` | CH duyarlılık: özet (17 satır). |

## Zenodo WSAP Toprak Sıcaklığı

<a id="zenodo-wsap"></a>

| Dosya | Açıklama |
|---|---|
| `datasets/zenodo_wsap_soil_temperature/wsap_stations.csv` | WSAP istasyon listesi (konum vb.). |
| `datasets/zenodo_wsap_soil_temperature/wsap_soil_temperature_daily_2030_2090.csv` | WSAP: günlük toprak sıcaklığı projeksiyonu 2030-2090. |
| `datasets/zenodo_wsap_soil_temperature/wsap_air_temperature_daily_2030_2090.csv` | WSAP: günlük hava sıcaklığı projeksiyonu 2030-2090. |
