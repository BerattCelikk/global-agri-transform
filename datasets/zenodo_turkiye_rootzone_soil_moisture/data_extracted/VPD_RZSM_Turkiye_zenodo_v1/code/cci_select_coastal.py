r"""Deviation 2026-11-29: pick, for each of the 5 coastal points, the nearest CCI cell (centre within
0.25 deg Euclidean of the point) with >= 1 valid observation (flag == 0, finite sm); ties -> north, then
west. Writes the chosen cell's daily series as <point_id>_cci_daily.parquet (the all-NaN tie-break file is
kept as <point_id>_cci_daily_tiebreak_sea.parquet), adds cell_rule to cci_cells.csv and appends the chosen
cells to logs\protocol_deviation_2026-11-29.md.

Usage: py scripts\cci_select_coastal.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(sys.argv[1])
EXT = ROOT / "data" / "raw" / "cci" / "extract_coastal"
CCI = ROOT / "data" / "processed" / "cci"
partial = sorted(EXT.glob("*_partial.parquet"))
if partial:
    sys.exit(f"partial years present, refetch first: {[p.name for p in partial]}")
D = pd.concat([pd.read_parquet(p) for p in sorted(EXT.glob("*.parquet"))], ignore_index=True)
cells = pd.read_csv(CCI / "cci_cells.csv")
if "cell_rule" not in cells.columns:
    cells["cell_rule"] = "tie_break_prereg"
    cells["prereg_cell_lat"] = cells["cell_lat"]; cells["prereg_cell_lon"] = cells["cell_lon"]
lines = ["", "## Chosen cells (filled in after the OPeNDAP fetch, before any estimate for these 5)", ""]
for pid, g in D.groupby("point_id"):
    i = cells.index[cells.point_id == pid][0]
    plat, plon = cells.at[i, "lat"], cells.at[i, "lon"]
    valid = g[(g["flag"] == 0) & np.isfinite(g["sm"])]
    cand = valid.groupby(["cand_lat", "cand_lon"]).size().rename("n_valid_days").reset_index()
    cand["dist_deg"] = np.sqrt((cand.cand_lat - plat) ** 2 + (cand.cand_lon - plon) ** 2)
    cand = cand[cand.dist_deg <= 0.25 + 1e-9]
    if cand.empty:
        lines.append(f"- {pid}: no cell within 0.25° has a valid observation; stays without CCI data.")
        continue
    cand["dist_r"] = cand.dist_deg.round(6)
    best = cand.sort_values(["dist_r", "cand_lat", "cand_lon"], ascending=[True, False, True]).iloc[0]
    sel = g[(g.cand_lat == best.cand_lat) & (g.cand_lon == best.cand_lon)].sort_values("date")
    old = CCI / f"{pid}_cci_daily.parquet"
    if old.exists() and not (CCI / f"{pid}_cci_daily_tiebreak_sea.parquet").exists():
        old.rename(CCI / f"{pid}_cci_daily_tiebreak_sea.parquet")
    sel[["date", "sm", "flag", "sm_uncertainty", "dnflag", "mode", "sensor"]].to_parquet(old, index=False)
    dkm = float(np.sqrt(((best.cand_lat - plat) * 111.2) ** 2 + ((best.cand_lon - plon) * 111.2 * np.cos(np.radians(plat))) ** 2))
    cells.loc[i, ["cell_lat", "cell_lon", "dist_deg", "dist_km", "cell_rule"]] = [best.cand_lat, best.cand_lon, best.dist_deg, dkm, "nearest_land_deviation"]
    others = "; ".join(f"({r.cand_lat}, {r.cand_lon}) {r.dist_deg:.3f}° n={r.n_valid_days}" for r in cand.itertuples())
    lines.append(f"- {pid} (point {plat}, {plon}): chosen cell {best.cand_lat}, {best.cand_lon}; "
                 f"{best.dist_deg:.3f}° ≈ {dkm:.1f} km; {int(best.n_valid_days)} valid days. Candidates with data: {others}")
    print(lines[-1])
cells.to_csv(CCI / "cci_cells.csv", index=False)
with open(ROOT / "logs" / "protocol_deviation_2026-11-29.md", "a", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
