# global-agri-transform — Veri Seti Kataloğu (README)

Bu depo, Türkiye ve Hollanda tarım-iklim verilerini içeren CSV dosyalarından oluşur. Aşağıda her CSV dosyasının yolu ve içeriğinin Türkçe açıklaması yer almaktadır. Toplam CSV sayısı: **331**.

## İçindekiler

- [Analiz Çıktıları (analysis_outputs)](#analysis_outputs)
- [4TU Otonom Sera 2019 — Hollanda (4tu_autonomous_greenhouse_2019_nl)](#4tu_autonomous_greenhouse_2019_nl)
- [4TU Otonom Sera — Hollanda (4tu_autonomous_greenhouse_nl)](#4tu_autonomous_greenhouse_nl)
- [Sera Damla Sulama Deneyi 2016 (4tu_greenhouse_drip_irrigation_nl)](#4tu_greenhouse_drip_irrigation_nl)
- [CBS Hollanda İstatistik (cbs_nl)](#cbs_nl)
- [DANS Twente Toprak Nemi (dans_twente_soil_moisture)](#dans_twente_soil_moisture)
- [Eurostat (eurostat)](#eurostat)
- [FAO AQUASTAT (fao_aquastat)](#fao_aquastat)
- [FAOSTAT (faostat)](#faostat)
- [KNMI Hollanda Meteoroloji (knmi)](#knmi)
- [NASA POWER (nasa_power)](#nasa_power)
- [Open-Meteo (open_meteo)](#open_meteo)
- [Open-Meteo CMIP6 İklim Projeksiyonları (open_meteo_cmip6)](#open_meteo_cmip6)
- [Our World in Data (ourworldindata)](#ourworldindata)
- [PDOK BRP Hollanda Parselleri (pdok_brp_nl)](#pdok_brp_nl)
- [TÜİK (tuik)](#tuik)
- [World Bank (worldbank)](#worldbank)
- [Zenodo Amersfoort Akıllı Şehir Ağaçları (zenodo_amersfoort_soiltrees)](#zenodo_amersfoort_soiltrees)
- [Zenodo ClireS Dairy Aydın Kuraklık (zenodo_cliresdairy_aydin_drought)](#zenodo_cliresdairy_aydin_drought)
- [Zenodo SensRes Türkiye-Hollanda Toprak (zenodo_sensres_turkiye_nl_soil)](#zenodo_sensres_turkiye_nl_soil)
- [Zenodo Steropes Türkiye Toprak (zenodo_steropes_turkiye_soil)](#zenodo_steropes_turkiye_soil)
- [Zenodo Türkiye Kök Bölgesi Toprak Nemi / VPD-RZSM (zenodo_turkiye_rootzone_soil_moisture)](#zenodo_turkiye_rootzone_soil_moisture)
- [Zenodo WSAP Toprak Sıcaklığı (zenodo_wsap_soil_temperature)](#zenodo_wsap_soil_temperature)

---

## Analiz Çıktıları (analysis_outputs)

<a id="analysis_outputs"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `analysis_outputs/annual_climate_TUR_NLD_2019-2024.csv` | 13 | Türkiye ve Hollanda için 2019-2024 yıllık iklim özeti: ortalama/maks/min sıcaklık, bağıl nem, toplam yağış, üst ve kök bölgesi toprak nemi, güneş radyasyonu. |
| `analysis_outputs/faostat_climate_merged.csv` | 251 | FAOSTAT ürün verileri (ekilen alan, üretim, verim) ile iklim değişkenlerinin birleştirilmiş tablosu (Türkiye/Hollanda). |

## 4TU Otonom Sera 2019 — Hollanda (4tu_autonomous_greenhouse_2019_nl)

<a id="4tu_autonomous_greenhouse_2019_nl"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/AICU/CropParameters.csv` | 24 | AICU ekibinin 2019 denemesinde bitki gelişim parametreleri (gövde uzunluğu, kalınlık, salkım sayısı, bitki yoğunluğu). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/AICU/GreenhouseClimate.csv` | 47810 | AICU ekibinin 2019 otonom sera denemesinde sera iklimi (CO2, sıcaklık, nem, havalandırma, sulama vb.) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/AICU/GrodanSens.csv` | 47810 | AICU ekibinin 2019 denemesinde Grodan slab sensörleri (EC, su içeriği, slab sıcaklığı). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/AICU/LabAnalysis.csv` | 11 | AICU ekibinin 2019 denemesinde sulama suyu ve drenaj suyu laboratuvar analizleri (pH, EC, besin elementleri). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/AICU/Production.csv` | 25 | AICU ekibinin 2019 denemesinde üretim/harvest (sınıf A/B meyve sayısı ve ağırlığı, salkım gelişimi). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/AICU/Resources.csv` | 167 | AICU ekibinin 2019 denemesinde kaynak tüketimi (ısı, elektrik, CO2, sulama, drenaj). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/AICU/TomQuality.csv` | 9 | AICU ekibinin 2019 denemesinde domates kalite ölçümü (tat, TSS, asit, su, ısırma, ağırlık, DMC). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Automatoes/CropParameters.csv` | 24 | Automatoes ekibinin 2019 denemesinde bitki gelişim parametreleri (gövde uzunluğu, kalınlık, salkım sayısı, bitki yoğunluğu). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Automatoes/GreenhouseClimate.csv` | 47810 | Automatoes ekibinin 2019 otonom sera denemesinde sera iklimi (CO2, sıcaklık, nem, havalandırma, sulama vb.) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Automatoes/GrodanSens.csv` | 47810 | Automatoes ekibinin 2019 denemesinde Grodan slab sensörleri (EC, su içeriği, slab sıcaklığı). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Automatoes/LabAnalysis.csv` | 11 | Automatoes ekibinin 2019 denemesinde sulama suyu ve drenaj suyu laboratuvar analizleri (pH, EC, besin elementleri). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Automatoes/Production.csv` | 24 | Automatoes ekibinin 2019 denemesinde üretim/harvest (sınıf A/B meyve sayısı ve ağırlığı, salkım gelişimi). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Automatoes/Resources.csv` | 167 | Automatoes ekibinin 2019 denemesinde kaynak tüketimi (ısı, elektrik, CO2, sulama, drenaj). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Automatoes/TomQuality.csv` | 9 | Automatoes ekibinin 2019 denemesinde domates kalite ölçümü (tat, TSS, asit, su, ısırma, ağırlık, DMC). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Digilog/CropParameters.csv` | 24 | Digilog ekibinin 2019 denemesinde bitki gelişim parametreleri (gövde uzunluğu, kalınlık, salkım sayısı, bitki yoğunluğu). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Digilog/GreenhouseClimate.csv` | 47810 | Digilog ekibinin 2019 otonom sera denemesinde sera iklimi (CO2, sıcaklık, nem, havalandırma, sulama vb.) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Digilog/GrodanSens.csv` | 47810 | Digilog ekibinin 2019 denemesinde Grodan slab sensörleri (EC, su içeriği, slab sıcaklığı). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Digilog/LabAnalysis.csv` | 11 | Digilog ekibinin 2019 denemesinde sulama suyu ve drenaj suyu laboratuvar analizleri (pH, EC, besin elementleri). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Digilog/Production.csv` | 24 | Digilog ekibinin 2019 denemesinde üretim/harvest (sınıf A/B meyve sayısı ve ağırlığı, salkım gelişimi). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Digilog/Resources.csv` | 167 | Digilog ekibinin 2019 denemesinde kaynak tüketimi (ısı, elektrik, CO2, sulama, drenaj). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Digilog/TomQuality.csv` | 9 | Digilog ekibinin 2019 denemesinde domates kalite ölçümü (tat, TSS, asit, su, ısırma, ağırlık, DMC). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/IUACAAS/CropParameters.csv` | 24 | IUACAAS ekibinin 2019 denemesinde bitki gelişim parametreleri (gövde uzunluğu, kalınlık, salkım sayısı, bitki yoğunluğu). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/IUACAAS/GreenhouseClimate.csv` | 47810 | IUACAAS ekibinin 2019 otonom sera denemesinde sera iklimi (CO2, sıcaklık, nem, havalandırma, sulama vb.) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/IUACAAS/GrodanSens.csv` | 47810 | IUACAAS ekibinin 2019 denemesinde Grodan slab sensörleri (EC, su içeriği, slab sıcaklığı). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/IUACAAS/LabAnalysis.csv` | 11 | IUACAAS ekibinin 2019 denemesinde sulama suyu ve drenaj suyu laboratuvar analizleri (pH, EC, besin elementleri). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/IUACAAS/Production.csv` | 24 | IUACAAS ekibinin 2019 denemesinde üretim/harvest (sınıf A/B meyve sayısı ve ağırlığı, salkım gelişimi). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/IUACAAS/Resources.csv` | 167 | IUACAAS ekibinin 2019 denemesinde kaynak tüketimi (ısı, elektrik, CO2, sulama, drenaj). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/IUACAAS/TomQuality.csv` | 9 | IUACAAS ekibinin 2019 denemesinde domates kalite ölçümü (tat, TSS, asit, su, ısırma, ağırlık, DMC). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Reference/CropParameters.csv` | 24 | Reference ekibinin 2019 denemesinde bitki gelişim parametreleri (gövde uzunluğu, kalınlık, salkım sayısı, bitki yoğunluğu). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Reference/GreenhouseClimate.csv` | 47810 | Reference ekibinin 2019 otonom sera denemesinde sera iklimi (CO2, sıcaklık, nem, havalandırma, sulama vb.) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Reference/GrodanSens.csv` | 47810 | Reference ekibinin 2019 denemesinde Grodan slab sensörleri (EC, su içeriği, slab sıcaklığı). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Reference/LabAnalysis.csv` | 11 | Reference ekibinin 2019 denemesinde sulama suyu ve drenaj suyu laboratuvar analizleri (pH, EC, besin elementleri). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Reference/Production.csv` | 25 | Reference ekibinin 2019 denemesinde üretim/harvest (sınıf A/B meyve sayısı ve ağırlığı, salkım gelişimi). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Reference/Resources.csv` | 167 | Reference ekibinin 2019 denemesinde kaynak tüketimi (ısı, elektrik, CO2, sulama, drenaj). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Reference/TomQuality.csv` | 9 | Reference ekibinin 2019 denemesinde domates kalite ölçümü (tat, TSS, asit, su, ısırma, ağırlık, DMC). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/TheAutomators/CropParameters.csv` | 24 | TheAutomators ekibinin 2019 denemesinde bitki gelişim parametreleri (gövde uzunluğu, kalınlık, salkım sayısı, bitki yoğunluğu). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/TheAutomators/GreenhouseClimate.csv` | 47810 | TheAutomators ekibinin 2019 otonom sera denemesinde sera iklimi (CO2, sıcaklık, nem, havalandırma, sulama vb.) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/TheAutomators/GrodanSens.csv` | 47810 | TheAutomators ekibinin 2019 denemesinde Grodan slab sensörleri (EC, su içeriği, slab sıcaklığı). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/TheAutomators/LabAnalysis.csv` | 11 | TheAutomators ekibinin 2019 denemesinde sulama suyu ve drenaj suyu laboratuvar analizleri (pH, EC, besin elementleri). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/TheAutomators/Production.csv` | 24 | TheAutomators ekibinin 2019 denemesinde üretim/harvest (sınıf A/B meyve sayısı ve ağırlığı, salkım gelişimi). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/TheAutomators/Resources.csv` | 167 | TheAutomators ekibinin 2019 denemesinde kaynak tüketimi (ısı, elektrik, CO2, sulama, drenaj). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/TheAutomators/TomQuality.csv` | 9 | TheAutomators ekibinin 2019 denemesinde domates kalite ölçümü (tat, TSS, asit, su, ısırma, ağırlık, DMC). |
| `datasets/4tu_autonomous_greenhouse_2019_nl/data_extracted/Weather/Weather.csv` | 47810 | Dış hava koşulları (sıcaklık, nem, radyasyon, yağış, rüzgar) zaman serisi (2019 denemesi). |

## 4TU Otonom Sera — Hollanda (4tu_autonomous_greenhouse_nl)

<a id="4tu_autonomous_greenhouse_nl"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/AiCU/CropManagement.csv` | 17 | AiCU ekibinin sera bitki yönetimi verileri (meyve büyümesi, yaprak oluşumu, budama, gövde uzaması, haftalar). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/AiCU/Greenhouse_climate.csv` | 33134 | AiCU ekibinin sera iklimi (CO2, sıcaklık, nem, havalandırma, ısıtma) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/AiCU/Irrigation.csv` | 117 | AiCU ekibinin sulama kayıtları (EC, drenaj, pH, su miktarı). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/AiCU/Production.csv` | 117 | AiCU ekibinin kümülatif üretim kayıtları (sınıf A/B sayı ve ağırlık, üretim değeri). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/AiCU/ResourceCalculations.csv` | 117 | AiCU ekibinin kaynak hesaplamaları (CO2 dozajı, lamba elektriği, ısıtma enerjisi, işçilik, net su). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/AiCU/vip.csv` | 33134 | AiCU ekibinin VIP (kontrol) sinyalleri zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Croperators/CropManagement.csv` | 17 | Croperators ekibinin sera bitki yönetimi verileri (meyve büyümesi, yaprak oluşumu, budama, gövde uzaması, haftalar). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Croperators/Greenhouse_climate.csv` | 33134 | Croperators ekibinin sera iklimi (CO2, sıcaklık, nem, havalandırma, ısıtma) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Croperators/Irrigation.csv` | 117 | Croperators ekibinin sulama kayıtları (EC, drenaj, pH, su miktarı). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Croperators/Production.csv` | 117 | Croperators ekibinin kümülatif üretim kayıtları (sınıf A/B sayı ve ağırlık, üretim değeri). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Croperators/ResourceCalculations.csv` | 117 | Croperators ekibinin kaynak hesaplamaları (CO2 dozajı, lamba elektriği, ısıtma enerjisi, işçilik, net su). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Croperators/vip.csv` | 33134 | Croperators ekibinin VIP (kontrol) sinyalleri zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/DeepGreens/CropManagement.csv` | 17 | DeepGreens ekibinin sera bitki yönetimi verileri (meyve büyümesi, yaprak oluşumu, budama, gövde uzaması, haftalar). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/DeepGreens/Greenhouse_climate.csv` | 33134 | DeepGreens ekibinin sera iklimi (CO2, sıcaklık, nem, havalandırma, ısıtma) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/DeepGreens/Irrigation.csv` | 117 | DeepGreens ekibinin sulama kayıtları (EC, drenaj, pH, su miktarı). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/DeepGreens/Production.csv` | 117 | DeepGreens ekibinin kümülatif üretim kayıtları (sınıf A/B sayı ve ağırlık, üretim değeri). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/DeepGreens/ResourceCalculations.csv` | 117 | DeepGreens ekibinin kaynak hesaplamaları (CO2 dozajı, lamba elektriği, ısıtma enerjisi, işçilik, net su). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/DeepGreens/vip.csv` | 33134 | DeepGreens ekibinin VIP (kontrol) sinyalleri zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Reference(Growers)/CropManagement.csv` | 17 | Reference(Growers) ekibinin sera bitki yönetimi verileri (meyve büyümesi, yaprak oluşumu, budama, gövde uzaması, haftalar). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Reference(Growers)/Greenhouse_climate.csv` | 33134 | Reference(Growers) ekibinin sera iklimi (CO2, sıcaklık, nem, havalandırma, ısıtma) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Reference(Growers)/Irrigation.csv` | 117 | Reference(Growers) ekibinin sulama kayıtları (EC, drenaj, pH, su miktarı). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Reference(Growers)/Production.csv` | 117 | Reference(Growers) ekibinin kümülatif üretim kayıtları (sınıf A/B sayı ve ağırlık, üretim değeri). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Reference(Growers)/ResourceCalculations.csv` | 117 | Reference(Growers) ekibinin kaynak hesaplamaları (CO2 dozajı, lamba elektriği, ısıtma enerjisi, işçilik, net su). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Reference(Growers)/vip.csv` | 33134 | Reference(Growers) ekibinin VIP (kontrol) sinyalleri zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Sonoma/CropManagement.csv` | 17 | Sonoma ekibinin sera bitki yönetimi verileri (meyve büyümesi, yaprak oluşumu, budama, gövde uzaması, haftalar). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Sonoma/Greenhouse_climate.csv` | 33134 | Sonoma ekibinin sera iklimi (CO2, sıcaklık, nem, havalandırma, ısıtma) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Sonoma/Irrigation.csv` | 117 | Sonoma ekibinin sulama kayıtları (EC, drenaj, pH, su miktarı). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Sonoma/Production.csv` | 117 | Sonoma ekibinin kümülatif üretim kayıtları (sınıf A/B sayı ve ağırlık, üretim değeri). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Sonoma/ResourceCalculations.csv` | 117 | Sonoma ekibinin kaynak hesaplamaları (CO2 dozajı, lamba elektriği, ısıtma enerjisi, işçilik, net su). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/Sonoma/vip.csv` | 33134 | Sonoma ekibinin VIP (kontrol) sinyalleri zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/iGrow/CropManagement.csv` | 17 | iGrow ekibinin sera bitki yönetimi verileri (meyve büyümesi, yaprak oluşumu, budama, gövde uzaması, haftalar). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/iGrow/Greenhouse_climate.csv` | 33134 | iGrow ekibinin sera iklimi (CO2, sıcaklık, nem, havalandırma, ısıtma) zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/iGrow/Irrigation.csv` | 117 | iGrow ekibinin sulama kayıtları (EC, drenaj, pH, su miktarı). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/iGrow/Production.csv` | 117 | iGrow ekibinin kümülatif üretim kayıtları (sınıf A/B sayı ve ağırlık, üretim değeri). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/iGrow/ResourceCalculations.csv` | 117 | iGrow ekibinin kaynak hesaplamaları (CO2 dozajı, lamba elektriği, ısıtma enerjisi, işçilik, net su). |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/iGrow/vip.csv` | 33134 | iGrow ekibinin VIP (kontrol) sinyalleri zaman serisi. |
| `datasets/4tu_autonomous_greenhouse_nl/data_extracted/meteo.csv` | 33134 | Dış meteoroloji verileri (mutlak nem, global radyasyon, PAR, yağış, sıcaklık, rüzgar vb.). |

## Sera Damla Sulama Deneyi 2016 (4tu_greenhouse_drip_irrigation_nl)

<a id="4tu_greenhouse_drip_irrigation_nl"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/4tu_greenhouse_drip_irrigation_nl/Greenhouse_data_experiment_drip_irrigation_2016.csv` | 2511 | 2016 damla sulama deneyi sera verisi (zaman, global radyasyon, sera sıcaklığı, nem, sulama, yağmur suyu, drenaj). |

## CBS Hollanda İstatistik (cbs_nl)

<a id="cbs_nl"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/cbs_nl/cbs_agri_labour_region_2000-2026.csv` | 4618 | CBS: Hollanda tarım işgücü (bölge, cinsiyet, düzenli/ailə işçileri, AWU iş hacmi, işletme sayıları) 2000-2026. |
| `datasets/cbs_nl/cbs_youth_15_27_labour_region_2005-2025.csv` | 1198 | CBS: 15-27 yaş genç nüfusun eğitim/istihdam durumu (bölge) 2005-2025. |

## DANS Twente Toprak Nemi (dans_twente_soil_moisture)

<a id="dans_twente_soil_moisture"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/dans_twente_soil_moisture/ITCSM_01_cd.csv` | 455924 | Twente toprak nemi gözlem serisi (ITC, University of Twente) — istasyon/bölge bazlı zaman serisi. |
| `datasets/dans_twente_soil_moisture/ITCSM_01_fg.csv` | 455951 | Twente toprak nemi gözlem serisi (ITC, University of Twente) — istasyon/bölge bazlı zaman serisi. |
| `datasets/dans_twente_soil_moisture/ITCSM_Hupsel_cd.csv` | 140279 | Twente toprak nemi gözlem serisi (ITC, University of Twente) — istasyon/bölge bazlı zaman serisi. |

## Eurostat (eurostat)

<a id="eurostat"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/eurostat/eurostat_crop_area_yield_NL_TR_2000-2023.csv` | 598 | Eurostat: Türkiye ve Hollanda için ürün bazlı ekim/harvest alanı ve verim (2000-2023). |
| `datasets/eurostat/eurostat_employment_agri_youth_nuts2_TUR_NLD_2014-2025.csv` | 1712 | Eurostat: 15-24 yaş tarım istihdamı (NUTS2 bölge) 2014-2025. |
| `datasets/eurostat/eurostat_farm_managers_age_NL_EU_2020-2023.csv` | 25 | Eurostat: Çiftlik yöneticilerinin yaş/cinsiyet/ekonomik büyüklük/alan dağılımı (NL ve EU) 2020-2023. |
| `datasets/eurostat/eurostat_irrigable_irrigated_area_2005-2023.csv` | 995 | Eurostat: Sulanabilir ve sulanan tarım alanı (ülke) 2005-2023. |
| `datasets/eurostat/eurostat_neet_urbanisation_NL_TR_2014-2025.csv` | 2468 | Eurostat: NEET (eğitim/istihdam dışında genç) oranları (kentleşme derecesi) 2014-2025. |
| `datasets/eurostat/eurostat_neet_youth_2015-2025.csv` | 298 | Eurostat: NEET genç oranları (cinsiyet/yaş) 2015-2025. |
| `datasets/eurostat/eurostat_neet_youth_nuts2_TUR_NLD_2014-2025.csv` | 3859 | Eurostat: NEET genç oranları (NUTS2 bölge) 2014-2025. |
| `datasets/eurostat/eurostat_youth_digital_skills_2021-2026.csv` | 144 | Eurostat: 16-24 yaş dijital beceri düzeyleri 2021-2026. |
| `datasets/eurostat/eurostat_youth_unemployment_2015-2025.csv` | 100 | Eurostat: Genç işsizlik (cinsiyet/yaş) 2015-2025. |
| `datasets/eurostat/eurostat_youth_unemployment_nuts2_TUR_NLD_2014-2025.csv` | 1291 | Eurostat: Genç işsizlik (NUTS2 bölge, eğitim düzeyi) 2014-2025. |

## FAO AQUASTAT (fao_aquastat)

<a id="fao_aquastat"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/fao_aquastat/turkey_irrigation_areas_by_province.csv` | 83 | FAO AQUASTAT: Türkiye illeri sulama alanları (donatılmış, yeraltı/yüzey suyu, fiilen sulanan) hektar. |

## FAOSTAT (faostat)

<a id="faostat"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/faostat/QCL/Production_Crops_Livestock_E_AreaCodes.csv` | 245 | FAOSTAT referans tablosu: ülke/alan kodları. |
| `datasets/faostat/QCL/Production_Crops_Livestock_E_Elements.csv` | 21 | FAOSTAT referans tablosu: element (ölçüm türü) kodları ve adları. |
| `datasets/faostat/QCL/Production_Crops_Livestock_E_Flags.csv` | 6 | FAOSTAT referans tablosu: bayrak (veri kalitesi) kodları ve açıklamaları. |
| `datasets/faostat/QCL/Production_Crops_Livestock_E_ItemCodes.csv` | 313 | FAOSTAT referans tablosu: ürün/kalem kodları. |
| `datasets/faostat/QCL/qcl_TUR_NLD_selected_crops.csv` | 1921 | FAOSTAT QCL: Türkiye ve Hollanda seçilmiş ürünler için alan/üretim/verim (1961-...). |
| `datasets/faostat/QCL/qcl_TUR_NLD_selected_crops_2000plus.csv` | 751 | FAOSTAT QCL: Türkiye ve Hollanda seçilmiş ürünler için alan/üretim/verim (2000+). |
| `datasets/faostat/QI/Production_Indices_E_AreaCodes.csv` | 246 | FAOSTAT referans tablosu: ülke/alan kodları. |
| `datasets/faostat/QI/Production_Indices_E_Elements.csv` | 3 | FAOSTAT referans tablosu: element (ölçüm türü) kodları ve adları. |
| `datasets/faostat/QI/Production_Indices_E_Flags.csv` | 2 | FAOSTAT referans tablosu: bayrak (veri kalitesi) kodları ve açıklamaları. |
| `datasets/faostat/QI/Production_Indices_E_ItemCodes.csv` | 205 | FAOSTAT referans tablosu: ürün/kalem kodları. |
| `datasets/faostat/QI/prodindices_TUR_NLD_2000plus.csv` | 6157 | FAOSTAT QI: Üretim endeksleri (Türkiye/Hollanda, 2000+). |
| `datasets/faostat/RL/Inputs_LandUse_E_AreaCodes.csv` | 285 | FAOSTAT referans tablosu: ülke/alan kodları. |
| `datasets/faostat/RL/Inputs_LandUse_E_Elements.csv` | 10 | FAOSTAT referans tablosu: element (ölçüm türü) kodları ve adları. |
| `datasets/faostat/RL/Inputs_LandUse_E_Flags.csv` | 6 | FAOSTAT referans tablosu: bayrak (veri kalitesi) kodları ve açıklamaları. |
| `datasets/faostat/RL/Inputs_LandUse_E_ItemCodes.csv` | 52 | FAOSTAT referans tablosu: ürün/kalem kodları. |
| `datasets/faostat/RL/landuse_TUR_NLD_2000plus.csv` | 933 | FAOSTAT RL: Arazi kullanım (ülke alanı, tarım alanı vb.) Türkiye/Hollanda 2000+. |

## KNMI Hollanda Meteoroloji (knmi)

<a id="knmi"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/knmi/knmi_235_de_kooy_daily_2019-2025.csv` | 2558 | KNMI: de Kooy istasyonu günlük meteoroloji (yağış, sıcaklık, nem, ET, radyasyon, güneşlenme, rüzgar, bulut) 2019-2025. |
| `datasets/knmi/knmi_260_de_bilt_daily_2019-2025.csv` | 2558 | KNMI: de Bilt istasyonu günlük meteoroloji (yağış, sıcaklık, nem, ET, radyasyon, güneşlenme, rüzgar, bulut) 2019-2025. |
| `datasets/knmi/knmi_269_lelystad_daily_2019-2025.csv` | 2558 | KNMI: Lelystad istasyonu günlük meteoroloji (yağış, sıcaklık, nem, ET, radyasyon, güneşlenme, rüzgar, bulut) 2019-2025. |
| `datasets/knmi/knmi_270_leeuwarden_daily_2019-2025.csv` | 2558 | KNMI: Leeuwarden istasyonu günlük meteoroloji (yağış, sıcaklık, nem, ET, radyasyon, güneşlenme, rüzgar, bulut) 2019-2025. |
| `datasets/knmi/knmi_280_groningen_daily_2019-2025.csv` | 2558 | KNMI: Groningen istasyonu günlük meteoroloji (yağış, sıcaklık, nem, ET, radyasyon, güneşlenme, rüzgar, bulut) 2019-2025. |
| `datasets/knmi/knmi_290_twenthe_daily_2019-2025.csv` | 2558 | KNMI: Twenthe istasyonu günlük meteoroloji (yağış, sıcaklık, nem, ET, radyasyon, güneşlenme, rüzgar, bulut) 2019-2025. |
| `datasets/knmi/knmi_344_rotterdam_daily_2019-2025.csv` | 2558 | KNMI: Rotterdam istasyonu günlük meteoroloji (yağış, sıcaklık, nem, ET, radyasyon, güneşlenme, rüzgar, bulut) 2019-2025. |
| `datasets/knmi/knmi_380_maastricht_daily_2019-2025.csv` | 2558 | KNMI: Maastricht istasyonu günlük meteoroloji (yağış, sıcaklık, nem, ET, radyasyon, güneşlenme, rüzgar, bulut) 2019-2025. |

## NASA POWER (nasa_power)

<a id="nasa_power"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/nasa_power/netherlands_lelystad_daily_2019-2024.csv` | 2210 | NASA POWER: netherlands lelystad konumu günlük agro-meteoroloji (sıcaklık, yağış, nem, radyasyon, rüzgar) 2019-2024. |
| `datasets/nasa_power/netherlands_wageningen_daily_2019-2024.csv` | 2210 | NASA POWER: netherlands wageningen konumu günlük agro-meteoroloji (sıcaklık, yağış, nem, radyasyon, rüzgar) 2019-2024. |
| `datasets/nasa_power/turkey_ankara_daily_2019-2024.csv` | 2210 | NASA POWER: turkey ankara konumu günlük agro-meteoroloji (sıcaklık, yağış, nem, radyasyon, rüzgar) 2019-2024. |
| `datasets/nasa_power/turkey_konya_daily_2019-2024.csv` | 2210 | NASA POWER: turkey konya konumu günlük agro-meteoroloji (sıcaklık, yağış, nem, radyasyon, rüzgar) 2019-2024. |

## Open-Meteo (open_meteo)

<a id="open_meteo"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/open_meteo/nld_emmeloord_daily_2019-2025.csv` | 2558 | Open-Meteo: Emmeloord (NL) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/nld_leeuwarden_daily_2019-2025.csv` | 2558 | Open-Meteo: Leeuwarden (NL) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/nld_lelystad_daily_2019-2025.csv` | 2558 | Open-Meteo: Lelystad (NL) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/nld_maastricht_daily_2019-2025.csv` | 2558 | Open-Meteo: Maastricht (NL) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/nld_naaldwijk_daily_2019-2025.csv` | 2558 | Open-Meteo: Naaldwijk (NL) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/nld_wageningen_daily_2019-2025.csv` | 2558 | Open-Meteo: Wageningen (NL) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_adana_daily_2019-2025.csv` | 2558 | Open-Meteo: Adana (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_ankara_daily_2019-2025.csv` | 2558 | Open-Meteo: Ankara (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_antalya_daily_2019-2025.csv` | 2558 | Open-Meteo: Antalya (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_bursa_daily_2019-2025.csv` | 2558 | Open-Meteo: Bursa (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_diyarbakir_daily_2019-2025.csv` | 2558 | Open-Meteo: Diyarbakir (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_izmir_daily_2019-2025.csv` | 2558 | Open-Meteo: Izmir (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_kayseri_daily_2019-2025.csv` | 2558 | Open-Meteo: Kayseri (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_konya_daily_2019-2025.csv` | 2558 | Open-Meteo: Konya (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_samsun_daily_2019-2025.csv` | 2558 | Open-Meteo: Samsun (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |
| `datasets/open_meteo/tur_sanliurfa_daily_2019-2025.csv` | 2558 | Open-Meteo: Sanliurfa (TR) günlük hava/toprak nemi (sıcaklık, yağış, ET0, toprak nemi 0-100cm, radyasyon, rüzgar, nem) 2019-2025. |

## Open-Meteo CMIP6 İklim Projeksiyonları (open_meteo_cmip6)

<a id="open_meteo_cmip6"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/open_meteo_cmip6/open_meteo_cmip6_annual_TUR_NLD_2015-2050.csv` | 429 | Open-Meteo CMIP6: Türkiye/Hollanda yıllık iklim projeksiyonu (2015-2050) (sıcaklık, sıcak günler, yağış, kurak gün). |
| `datasets/open_meteo_cmip6/open_meteo_cmip6_daily_TUR_NLD_2015-2050.csv` | 156329 | Open-Meteo CMIP6: Türkiye/Hollanda günlük iklim projeksiyonu (2015-2050) (sıcaklık, yağış). |

## Our World in Data (ourworldindata)

<a id="ourworldindata"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/ourworldindata/owid_agricultural-water-withdrawals_TUR_NLD.csv` | 66 | Our World in Data: Tarımsal su çekimi (Türkiye/Hollanda, yıllık). |
| `datasets/ourworldindata/owid_crop_yields_TUR_NLD.csv` | 133 | Our World in Data: Ürün verimleri (Türkiye/Hollanda, tarihsel). |
| `datasets/ourworldindata/owid_fertilizer-use-per-hectare-of-cropland_TUR_NLD.csv` | 129 | Our World in Data: Hektar başına gübre kullanımı (Türkiye/Hollanda). |
| `datasets/ourworldindata/owid_share-of-land-area-used-for-agriculture_TUR_NLD.csv` | 127 | Our World in Data: Tarım için kullanılan arazi payı (Türkiye/Hollanda). |
| `datasets/ourworldindata/owid_value-of-agricultural-production_TUR_NLD.csv` | 69 | Our World in Data: Tarımsal üretim değeri (Türkiye/Hollanda). |

## PDOK BRP Hollanda Parselleri (pdok_brp_nl)

<a id="pdok_brp_nl"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/pdok_brp_nl/brp_parcels_wageningen_lelystad_2025.csv` | 3121 | PDOK BRP: Wageningen ve Lelystad çevresi tarla parselleri (parcel_id, kategori, ürün, yıl, durum, merkez koordinat, alan) 2025. |

## TÜİK (tuik)

<a id="tuik"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/tuik/tuik_labour_force_province_2023.csv` | 83 | TÜİK: İl bazında işgücü (katılım, istihdam, işsizlik oranları) 2023. |
| `datasets/tuik/tuik_neet_youth_age_2020-2025.csv` | 55 | TÜİK: Genç NEET oranları (cinsiyet/yaş grubu) 2020-2025. |

## World Bank (worldbank)

<a id="worldbank"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/worldbank/wb_agri_employment_share_TUR_NLD_2000-2025.csv` | 53 | World Bank: Tarımsal istihdam payı (Türkiye/Hollanda) 2000-2025. |
| `datasets/worldbank/wb_agri_indicators_TUR_NLD_2000-2024.csv` | 347 | World Bank: Tarım göstergeleri (işlenebilir arazi vb.) Türkiye/Hollanda 2000-2024. |
| `datasets/worldbank/wb_irrigation_youth_TUR_NLD_2000-2025.csv` | 299 | World Bank: Sulanan tarım alanı payı ve gençlik göstergeleri Türkiye/Hollanda 2000-2025. |
| `datasets/worldbank/wb_youth_rural_education_energy_TUR_NLD_2005-2024.csv` | 248 | World Bank: Genç/rural eğitim ve enerji göstergeleri Türkiye/Hollanda 2005-2024. |

## Zenodo Amersfoort Akıllı Şehir Ağaçları (zenodo_amersfoort_soiltrees)

<a id="zenodo_amersfoort_soiltrees"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/zenodo_amersfoort_soiltrees/smart_city_trees_climate_202304181204.csv` | 35043 | Amersfoort akıllı şehir ağaçları: ağaç konumlarında iklim sensörleri (nem, sıcaklık) zaman serisi. |
| `datasets/zenodo_amersfoort_soiltrees/smart_city_trees_soil_moisture_202304181150.csv` | 111034 | Amersfoort akıllı şehir ağaçları: ağaç kök bölgesinde toprak nemi (VWC, derinlik) zaman serisi. |

## Zenodo ClireS Dairy Aydın Kuraklık (zenodo_cliresdairy_aydin_drought)

<a id="zenodo_cliresdairy_aydin_drought"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/zenodo_cliresdairy_aydin_drought/aydin_hist_crops_attributes.csv` | 153 | Aydın ili ilçe/ürün bazlı üretim özellikleri (alan, miktar, verim, paylar). |
| `datasets/zenodo_cliresdairy_aydin_drought/dairy_locations.csv` | 3675 | Aydın ili süt çiftliği konumları (ilçe, köy, enlem/boylam). |

## Zenodo SensRes Türkiye-Hollanda Toprak (zenodo_sensres_turkiye_nl_soil)

<a id="zenodo_sensres_turkiye_nl_soil"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/zenodo_sensres_turkiye_nl_soil/turkey/soil_observations/Tr_Cum.csv` | 81 | Türkiye toprak gözlemleri (kil, silt, kum, doygunluk, pH, EC, CaCO3, SOC) nokta bazlı. |

## Zenodo Steropes Türkiye Toprak (zenodo_steropes_turkiye_soil)

<a id="zenodo_steropes_turkiye_soil"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/zenodo_steropes_turkiye_soil/steropes_turkiye_soil_samples.csv` | 214 | Steropes: Türkiye toprak örnekleri (kum/silt/kil, EC, pH, CaCO3, organik madde/karbon, hacim ağırlığı, agregat stabilitesi, nem). |

## Zenodo Türkiye Kök Bölgesi Toprak Nemi / VPD-RZSM (zenodo_turkiye_rootzone_soil_moisture)

<a id="zenodo_turkiye_rootzone_soil_moisture"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/preregistration/points_batch1_preregistered.csv` | 61 | Ön kayıt: 60 noktalık batch-1 listesi (nokta_id, enlem, boylam, arazi örtüsü, stratum). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/H6_period_dml.csv` | 1201 | H6: dönemsel (tarihsel vs güncel) DML sonuçları. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/H6_point_deltas.csv` | 601 | H6: nokta bazlı delta (tarihsel vs güncel) sonuçları. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/H6_summary.csv` | 81 | H6: özet istatistikler (medyan, çeyrekler, testler). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/H6_vpd_change.csv` | 61 | H6: VPD değişim özeti (sd anomalisi, ortalama VPD). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/NUMBERS.csv` | 251 | Makale sayısal sonuçlarının anahtar değerleri (N001...). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/batch1_dml_E1B.csv` | 1801 | Batch-1 DML sonuçları (E1B spesifikasyonu). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_coverage.csv` | 67 | CCI veri kapsama raporu (nokta bazlı). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_coverage_coastal5.csv` | 6 | CCI veri kapsama raporu (sahil 5km alt kümesi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_coverage_prereg_run.csv` | 67 | CCI veri kapsama raporu (ön kayıt çalıştırması). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_dml_E1B.csv` | 5761 | CCI tabanlı DML sonuçları (E1B). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_dml_E1B_coastal5.csv` | 271 | CCI DML sonuçları (sahil 5km alt kümesi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_dml_E1B_prereg_run.csv` | 5491 | CCI DML sonuçları (ön kayıt çalıştırması). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/cci_sample_check.csv` | 7681 | CCI örnek kontrol sonuçları (farklı örnekler/spesifikasyonlar). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/climate_lc_model.csv` | 101 | İklim/arazi örtüsü modeli katsayıları (WLS). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/climate_lc_model_inputs.csv` | 301 | İklim/arazi örtüsü modeli girdileri (nokta bazlı). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/fig8_annual_median_anomalies.csv` | 68 | Şekil 8: yıllık medyan anomaliler (VPD, RZSM). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/literature_comparison.csv` | 25 | Literatür karşılaştırma tablosu. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_descriptives.csv` | 31 | Pilot: tanımlayıcı istatistikler (site bazlı). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_dml_E1B.csv` | 181 | Pilot: DML sonuçları (E1B) — tanısal. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_dml_sensitivity_future_forcing.csv` | 145 | Pilot: gelecek zorlama duyarlılık analizi. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_dml_theta.csv` | 61 | Pilot: theta tahminleri — tanısal. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_inventory.csv` | 7 | Pilot: veri envanteri (saatlik kayıtlar). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_pcmciplus_links.csv` | 151 | Pilot: PCMCI+ nedensel bağlantılar. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/pilot_vpd_qc.csv` | 7 | Pilot: VPD kalite kontrol özeti. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/posthoc_magnitude_dry_summer.csv` | 61 | Post-hoc: kurak yaz büyüklük analizi. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/posthoc_sensitivity_CH.csv` | 121 | Post-hoc: CH duyarlılık analizi. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/practical_magnitude_sites.csv` | 61 | Pratik büyüklük: site bazlı sonuçlar. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/practical_magnitude_summary.csv` | 73 | Pratik büyüklük: özet. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/sens_ch_sites.csv` | 241 | CH duyarlılık: site bazlı. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/results/sens_ch_summary.csv` | 17 | CH duyarlılık: özet. |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/ARDAHAN_GRASS_p0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — ARDAHAN_GRASS_p0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_36.6_37.6.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_36.6_37.6 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_37.1_39.6.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_37.1_39.6 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_37.3_35.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_37.3_35.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_38.0_39.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_38.0_39.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_38.1_29.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_38.1_29.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_38.6_27.0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_38.6_27.0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_38.8_38.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_38.8_38.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_38.9_41.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_38.9_41.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_39.1_30.0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_39.1_30.0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_39.1_31.7.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_39.1_31.7 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_39.1_35.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_39.1_35.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_39.1_36.4.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_39.1_36.4 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_39.1_42.5.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_39.1_42.5 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_39.3_37.0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_39.3_37.0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_39.5_30.8.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_39.5_30.8 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_39.7_33.1.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_39.7_33.1 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_40.0_41.8.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_40.0_41.8 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_40.3_33.8.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_40.3_33.8 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_40.5_35.1.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_40.5_35.1 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/CROP_41.5_26.4.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — CROP_41.5_26.4 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_36.2_29.7.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_36.2_29.7 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_36.3_35.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_36.3_35.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_37.0_36.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_37.0_36.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_37.5_31.0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_37.5_31.0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_37.6_36.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_37.6_36.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_37.7_29.0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_37.7_29.0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_38.0_28.6.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_38.0_28.6 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_39.5_35.8.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_39.5_35.8 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_39.9_26.5.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_39.9_26.5 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_40.3_39.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_40.3_39.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_40.4_37.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_40.4_37.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_40.6_39.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_40.6_39.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_40.7_40.6.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_40.7_40.6 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_40.8_37.8.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_40.8_37.8 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_40.8_38.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_40.8_38.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_40.8_40.2.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_40.8_40.2 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_41.0_32.1.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_41.0_32.1 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_41.2_41.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_41.2_41.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_41.6_32.5.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_41.6_32.5 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/FORE_41.7_32.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — FORE_41.7_32.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_36.6_29.7.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_36.6_29.7 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_36.7_36.8.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_36.7_36.8 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_37.1_32.6.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_37.1_32.6 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_37.2_29.8.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_37.2_29.8 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_37.3_41.4.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_37.3_41.4 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_37.6_32.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_37.6_32.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_37.6_40.1.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_37.6_40.1 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_37.7_37.7.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_37.7_37.7 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_37.9_37.0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_37.9_37.0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_37.9_38.2.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_37.9_38.2 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_38.1_39.1.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_38.1_39.1 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_38.3_37.4.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_38.3_37.4 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_38.5_29.0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_38.5_29.0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_39.3_26.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_39.3_26.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_39.7_30.4.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_39.7_30.4 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_39.9_31.8.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_39.9_31.8 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_40.1_36.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_40.1_36.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_40.4_43.3.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_40.4_43.3 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_41.0_34.9.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_41.0_34.9 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/GRAS_41.1_42.7.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — GRAS_41.1_42.7 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/HARRAN_CROP_IRR_p0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — HARRAN_CROP_IRR_p0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/KONYA_CROP_p0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — KONYA_CROP_p0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/TOROS_FOREST_p0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — TOROS_FOREST_p0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/TRAKYA_CROP_p0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — TRAKYA_CROP_p0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/cci_daily/YENICE_FOREST_p0.csv` | 16864 | CCI (ESA CCI Soil Moisture) günlük toprak nemi serisi — YENICE_FOREST_p0 (1978-2024). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/ARDAHAN_GRASS_p0.csv` | 3498 | Haftalık VPD-RZSM serisi — ARDAHAN_GRASS_p0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_36.6_37.6.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_36.6_37.6 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_37.1_39.6.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_37.1_39.6 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_37.3_35.9.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_37.3_35.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_38.0_39.9.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_38.0_39.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_38.1_29.9.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_38.1_29.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_38.6_27.0.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_38.6_27.0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_38.8_38.3.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_38.8_38.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_38.9_41.3.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_38.9_41.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_39.1_30.0.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_39.1_30.0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_39.1_31.7.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_39.1_31.7 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_39.1_35.3.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_39.1_35.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_39.1_36.4.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_39.1_36.4 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_39.1_42.5.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_39.1_42.5 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_39.3_37.0.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_39.3_37.0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_39.5_30.8.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_39.5_30.8 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_39.7_33.1.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_39.7_33.1 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_40.0_41.8.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_40.0_41.8 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_40.3_33.8.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_40.3_33.8 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_40.5_35.1.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_40.5_35.1 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/CROP_41.5_26.4.csv` | 3498 | Haftalık VPD-RZSM serisi — CROP_41.5_26.4 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_36.2_29.7.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_36.2_29.7 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_36.3_35.9.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_36.3_35.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_37.0_36.3.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_37.0_36.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_37.5_31.0.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_37.5_31.0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_37.6_36.3.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_37.6_36.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_37.7_29.0.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_37.7_29.0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_38.0_28.6.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_38.0_28.6 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_39.5_35.8.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_39.5_35.8 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_39.9_26.5.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_39.9_26.5 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_40.3_39.3.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_40.3_39.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_40.4_37.9.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_40.4_37.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_40.6_39.3.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_40.6_39.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_40.7_40.6.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_40.7_40.6 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_40.8_37.8.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_40.8_37.8 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_40.8_38.9.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_40.8_38.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_40.8_40.2.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_40.8_40.2 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_41.0_32.1.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_41.0_32.1 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_41.2_41.9.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_41.2_41.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_41.6_32.5.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_41.6_32.5 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/FORE_41.7_32.9.csv` | 3498 | Haftalık VPD-RZSM serisi — FORE_41.7_32.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_36.6_29.7.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_36.6_29.7 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_36.7_36.8.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_36.7_36.8 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_37.1_32.6.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_37.1_32.6 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_37.2_29.8.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_37.2_29.8 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_37.3_41.4.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_37.3_41.4 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_37.6_32.3.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_37.6_32.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_37.6_40.1.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_37.6_40.1 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_37.7_37.7.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_37.7_37.7 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_37.9_37.0.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_37.9_37.0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_37.9_38.2.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_37.9_38.2 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_38.1_39.1.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_38.1_39.1 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_38.3_37.4.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_38.3_37.4 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_38.5_29.0.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_38.5_29.0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_39.3_26.3.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_39.3_26.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_39.7_30.4.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_39.7_30.4 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_39.9_31.8.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_39.9_31.8 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_40.1_36.9.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_40.1_36.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_40.4_43.3.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_40.4_43.3 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_41.0_34.9.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_41.0_34.9 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/GRAS_41.1_42.7.csv` | 3498 | Haftalık VPD-RZSM serisi — GRAS_41.1_42.7 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/HARRAN_CROP_IRR_p0.csv` | 3498 | Haftalık VPD-RZSM serisi — HARRAN_CROP_IRR_p0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/KONYA_CROP_p0.csv` | 3498 | Haftalık VPD-RZSM serisi — KONYA_CROP_p0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/TOROS_FOREST_p0.csv` | 3498 | Haftalık VPD-RZSM serisi — TOROS_FOREST_p0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/TRAKYA_CROP_p0.csv` | 3498 | Haftalık VPD-RZSM serisi — TRAKYA_CROP_p0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/series/weekly/YENICE_FOREST_p0.csv` | 3498 | Haftalık VPD-RZSM serisi — YENICE_FOREST_p0 (VPD anomalisi ve kök bölgesi toprak nemi). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/sites/site_list.csv` | 67 | Çalışma noktalarının listesi (site). |
| `datasets/zenodo_turkiye_rootzone_soil_moisture/data_extracted/VPD_RZSM_Turkiye_zenodo_v1/sites/turkiye_grid_0p1_static.csv` | 9201 | Türkiye 0.1° grid statik değişkenler (yükseklik vb.). |

## Zenodo WSAP Toprak Sıcaklığı (zenodo_wsap_soil_temperature)

<a id="zenodo_wsap_soil_temperature"></a>

| Dosya (yol) | Satır | Açıklama |
|---|---:|---|
| `datasets/zenodo_wsap_soil_temperature/wsap_air_temperature_daily_2030_2090.csv` | 5841 | WSAP: günlük hava sıcaklığı projeksiyonları (2030-2090). |
| `datasets/zenodo_wsap_soil_temperature/wsap_soil_temperature_daily_2030_2090.csv` | 29201 | WSAP: günlük toprak sıcaklığı projeksiyonları (2030-2090). |
| `datasets/zenodo_wsap_soil_temperature/wsap_stations.csv` | 3 | WSAP: istasyon listesi (konum bilgileri). |
