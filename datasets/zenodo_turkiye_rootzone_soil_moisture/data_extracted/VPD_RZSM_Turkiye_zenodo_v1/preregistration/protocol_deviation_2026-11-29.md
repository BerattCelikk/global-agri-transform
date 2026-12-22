# 2026-11-29 — Deviation: nearest valid-land CCI cell for 5 coastal points

Separate file so the pre-registered text in protocol_deviations.md stays unchanged.

Deviation: nearest valid-land CCI cell for 5 coastal points whose tie-break cell was sea (all-NaN).
Decided by owner 2026-11-29 after seeing CCI results for the other 61 points but before any estimate
for these 5. Owner's confirmation in the project thread, 2026-11-29 16:31 UTC ("başla"), after being
told that this is a post-hoc deviation.

Rule: among the 0.25° cells whose centre is within 0.25° of the point, pick the nearest one with ≥1
valid observation; ties → north/west.
- Points: CROP_38.6_27.0, FORE_36.2_29.7, FORE_40.8_40.2, FORE_36.3_35.9, GRAS_39.3_26.3.
- Distance = Euclidean distance in degrees between cell centre and point (same measure for "within
  0.25°" and "nearest"). Valid = flag == 0 and finite sm on at least one day 1978-11-01..2024-12-31.
  Ties: northern cell first, then western cell.
- Data route: CEDA OPeNDAP subsetting of the same v09.2 daily files (3×3 neighbourhood around the
  original tie-break cell, which contains every cell within 0.25° of the point).
- Everything else (quality, weekly, anomalies, estimation, comparators on the same weeks) unchanged.
- Chosen cell, distance and rule recorded in data\processed\cci\cci_cells.csv, column cell_rule:
  "tie_break_prereg" for the other 61 points, "nearest_land_deviation" for these 5. Result rows carry
  the same column; summaries are reported for all 66 and for the 61 pre-registered points.

## Chosen cells (filled in after the OPeNDAP fetch, before any estimate for these 5)

- CROP_38.6_27.0 (point 38.6, 27.0): chosen cell 38.625, 27.125; 0.127° ≈ 11.2 km; 10002 valid days. Candidates with data: (38.625, 27.125) 0.127° n=10002
- FORE_36.2_29.7 (point 36.2, 29.7): chosen cell 36.375, 29.625; 0.190° ≈ 20.6 km; 8382 valid days. Candidates with data: (36.375, 29.625) 0.190° n=8382; (36.375, 29.875) 0.247° n=8098
- FORE_36.3_35.9: no cell within 0.25° has a valid observation; stays without CCI data.
- FORE_40.8_40.2 (point 40.8, 40.2): chosen cell 40.875, 40.375; 0.190° ≈ 16.9 km; 4577 valid days. Candidates with data: (40.625, 40.125) 0.190° n=6397; (40.625, 40.375) 0.247° n=5864; (40.875, 40.375) 0.190° n=4577
- GRAS_39.3_26.3: no cell within 0.25° has a valid observation; stays without CCI data.
