r"""Figure 1 in QGIS (PyQGIS, headless). Run with the QGIS python:
  "C:\Program Files\QGIS 3.44.15\bin\python-qgis-ltr.bat" scripts\make_fig1_qgis.py <project_root>
Inputs (from scripts\fig1_qgis_prep.py, which reads the existing result tables; no new estimation):
  data\gis\fig1_points.csv, data\gis\hillshade_tr.tif, results\figures\qgis\fig1_colorbar.svg
  Natural Earth 10m admin-0, admin-1, lakes (public domain) in data\raw\boundaries\
Outputs: results\figures\fig1_site_map_qgis.png (300 dpi), .pdf, .qgz
"""
import sys
from pathlib import Path
root = Path(sys.argv[1])
from qgis.core import (QgsApplication, QgsProject, QgsVectorLayer, QgsRasterLayer, QgsCoordinateReferenceSystem, QgsRectangle,
                       QgsCoordinateTransform, QgsPrintLayout, QgsLayoutItemMap, QgsLayoutPoint, QgsLayoutSize, QgsUnitTypes,
                       QgsLayoutItemScaleBar, QgsLayoutItemLegend, QgsLayoutItemPicture, QgsLayoutItemLabel, QgsLayoutExporter,
                       QgsFillSymbol, QgsMarkerSymbol, QgsSimpleMarkerSymbolLayerBase, QgsRuleBasedRenderer, QgsProperty,
                       QgsSymbolLayer, QgsTextFormat, QgsLayoutItemMapGrid, QgsSingleSymbolRenderer, QgsLegendStyle,
                       QgsLayoutItemMapOverview, QgsLegendRenderer, QgsLayoutMeasurement, QgsFeature, QgsGeometry, QgsPointXY,
                       QgsSingleBandGrayRenderer, QgsContrastEnhancement, QgsField)
from qgis.PyQt.QtGui import QColor, QFont, QPainter
from qgis.PyQt.QtCore import QVariant

QgsApplication.setPrefixPath(r"C:\Program Files\QGIS 3.44.15\apps\qgis-ltr", True)
app = QgsApplication([], False); app.initQgis()
P = QgsProject.instance(); P.clear()
PROJ4 = "+proj=lcc +lat_0=39 +lon_0=35 +lat_1=37 +lat_2=41 +datum=WGS84 +units=m +no_defs"
CRS = QgsCoordinateReferenceSystem.fromProj(PROJ4); P.setCrs(CRS)
B = root / "data" / "raw" / "boundaries"; G = root / "data" / "gis"; OUT = root / "results" / "figures"
MM = QgsUnitTypes.LayoutMillimeters
INK, INK2, MUTED = QColor("#1f1f1d"), QColor("#52514e"), QColor("#898781")
SEA = "#d9e6ef"


def txt(size=7, bold=False, color=INK):
    f = QgsTextFormat(); fn = QFont("Arial"); fn.setBold(bold); f.setFont(fn); f.setSize(size); f.setColor(color); return f


def fill(**kw):
    return QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({k: str(v) for k, v in kw.items()}))


FILLCOL = QgsSymbolLayer.Property.FillColor if hasattr(QgsSymbolLayer, "Property") else QgsSymbolLayer.PropertyFillColor
SH = {"cropland": (QgsSimpleMarkerSymbolLayerBase.Circle, "Cropland", 2.5), "forest": (QgsSimpleMarkerSymbolLayerBase.Square, "Forest", 2.3),
      "grass_shrub": (QgsSimpleMarkerSymbolLayerBase.Triangle, "Grass/shrub", 2.8)}


def marker(shape, size, fillc="#ffffff", outline="#2b2b29", width=0.22):
    s = QgsMarkerSymbol.createSimple({"name": "circle", "size": str(size), "color": fillc, "outline_color": outline, "outline_width": str(width)})
    s.symbolLayer(0).setShape(shape); return s


# ---------------- layers ----------------
cty = QgsVectorLayer(str(B / "ne_10m_admin_0_countries.geojson"), "Countries", "ogr")
other = cty.clone(); other.setName("Neighbouring countries"); other.setSubsetString("\"ADM0_A3\" <> 'TUR'")
other.setRenderer(fill(color="#e7e5df", outline_color="#bdbbb3", outline_width=0.15))
turf = cty.clone(); turf.setName("Türkiye"); turf.setSubsetString("\"ADM0_A3\" = 'TUR'"); turf.setRenderer(fill(color="#faf9f5", outline_style="no"))
turl = cty.clone(); turl.setName("Türkiye outline"); turl.setSubsetString("\"ADM0_A3\" = 'TUR'")
turl.setRenderer(fill(style="no", outline_color="#3a3a38", outline_width=0.3))
prov = QgsVectorLayer(str(B / "ne_10m_admin_1_states_provinces.geojson"), "Provinces", "ogr"); prov.setSubsetString("\"adm0_a3\" = 'TUR'")
prov.setRenderer(fill(style="no", outline_color="#b3b1aa", outline_width=0.1))
lakes = QgsVectorLayer(str(B / "ne_10m_lakes.geojson"), "Lakes", "ogr"); lakes.setRenderer(fill(color=SEA, outline_color="#b7c9d6", outline_width=0.08))
hs = QgsRasterLayer(str(G / "hillshade_tr.tif"), "Relief")
r = QgsSingleBandGrayRenderer(hs.dataProvider(), 1)
ce = QgsContrastEnhancement(hs.dataProvider().dataType(1)); ce.setContrastEnhancementAlgorithm(QgsContrastEnhancement.StretchToMinimumMaximum)
ce.setMinimumValue(120); ce.setMaximumValue(225); r.setContrastEnhancement(ce); r.setOpacity(0.75); hs.setRenderer(r)
hs.setBlendMode(QPainter.CompositionMode_Multiply)
try:
    dp = hs.dataProvider(); dp.setZoomedInResamplingMethod(dp.ResamplingMethod.Bilinear); dp.setZoomedOutResamplingMethod(dp.ResamplingMethod.Bilinear)
except Exception:
    pass

uri = f"file:///{(G / 'fig1_points.csv').as_posix()}?delimiter=,&xField=lon&yField=lat&crs=EPSG:4326&field=sig:integer&field=theta:double"
pts = QgsVectorLayer(uri, "Sites", "delimitedtext")
rr = QgsRuleBasedRenderer.Rule(None)
for cls, (shape, lab, size) in SH.items():
    s1 = marker(shape, size); s1.symbolLayer(0).setDataDefinedProperty(FILLCOL, QgsProperty.fromField("fill"))
    rr.appendChild(QgsRuleBasedRenderer.Rule(s1, 0, 0, f"\"lc_class\" = '{cls}' AND \"sig\" = 1", lab))
    rr.appendChild(QgsRuleBasedRenderer.Rule(marker(shape, size, "#ffffff", "#1f1f1d", 0.4), 0, 0, f"\"lc_class\" = '{cls}' AND \"sig\" = 0", lab + " (n.s.)"))
pts.setRenderer(QgsRuleBasedRenderer(rr))

# legend-only layer (not drawn on the map)
leg = QgsVectorLayer("Point?crs=EPSG:4326&field=k:string", "Legend", "memory")
pr = leg.dataProvider(); feats = []
for k in ["cropland", "forest", "grass_shrub", "ns"]:
    f = QgsFeature(leg.fields()); f.setAttribute("k", k); f.setGeometry(QgsGeometry.fromPointXY(QgsPointXY(0, 0))); feats.append(f)
pr.addFeatures(feats)
lr = QgsRuleBasedRenderer.Rule(None)
for cls, (shape, lab, size) in SH.items():
    lr.appendChild(QgsRuleBasedRenderer.Rule(marker(shape, size, "#9ec5f4"), 0, 0, f"\"k\" = '{cls}'", lab))
lr.appendChild(QgsRuleBasedRenderer.Rule(marker(QgsSimpleMarkerSymbolLayerBase.Circle, 2.5, "#ffffff", "#1f1f1d", 0.4), 0, 0, "\"k\" = 'ns'", "p ≥ 0.05"))
leg.setRenderer(QgsRuleBasedRenderer(lr))

for lyr in [other, turf, hs, lakes, prov, turl, pts, leg]:
    if not lyr.isValid():
        raise SystemExit(f"invalid layer {lyr.name()}")
    P.addMapLayer(lyr)
ORDER = [pts, turl, prov, lakes, hs, turf, other]
tree = P.layerTreeRoot(); tree.setHasCustomLayerOrder(True); tree.setCustomLayerOrder(ORDER + [leg])

# ---------------- layout ----------------
L = QgsPrintLayout(P); L.initializeDefaults(); L.setName("Figure 1")
to_lcc = QgsCoordinateTransform(QgsCoordinateReferenceSystem("EPSG:4326"), CRS, P)
ext = to_lcc.transformBoundingBox(QgsRectangle(25.6, 35.75, 45.1, 42.3))
MX, MY, MW = 9.0, 2.0, 141.0
MH = MW * ext.height() / ext.width()
PW, PH = 175.0, MY + MH + 10.5
L.pageCollection().page(0).setPageSize(QgsLayoutSize(PW, PH, MM))

M = QgsLayoutItemMap(L); M.setCrs(CRS); M.setLayers(ORDER); M.setKeepLayerSet(True)
M.attemptMove(QgsLayoutPoint(MX, MY, MM)); M.attemptResize(QgsLayoutSize(MW, MH, MM)); M.zoomToExtent(ext)
M.setBackgroundColor(QColor(SEA)); M.setFrameEnabled(True); M.setFrameStrokeColor(QColor("#6f6e69"))
M.setFrameStrokeWidth(QgsLayoutMeasurement(0.25, MM)); L.addLayoutItem(M)

g = QgsLayoutItemMapGrid("graticule", M); M.grids().addGrid(g)
g.setCrs(QgsCoordinateReferenceSystem("EPSG:4326")); g.setIntervalX(2); g.setIntervalY(1)
g.setStyle(QgsLayoutItemMapGrid.FrameAnnotationsOnly); g.setAnnotationEnabled(True); g.setAnnotationTextFormat(txt(6.5, color=INK2))
g.setAnnotationFormat(QgsLayoutItemMapGrid.CustomFormat)
g.setAnnotationExpression("CASE WHEN @grid_axis = 'x' THEN to_string(@grid_number) || '°E' ELSE to_string(@grid_number) || '°N' END")
for side in (QgsLayoutItemMapGrid.Left, QgsLayoutItemMapGrid.Bottom):
    g.setAnnotationPosition(QgsLayoutItemMapGrid.OutsideMapFrame, side)
for side in (QgsLayoutItemMapGrid.Right, QgsLayoutItemMapGrid.Top):
    g.setAnnotationDisplay(QgsLayoutItemMapGrid.HideAll, side)
g.setAnnotationDirection(QgsLayoutItemMapGrid.Vertical, QgsLayoutItemMapGrid.Left)
g.setFrameStyle(QgsLayoutItemMapGrid.ExteriorTicks); g.setFrameWidth(0.9); g.setFramePenSize(0.25); g.setFramePenColor(QColor("#6f6e69"))
g.setAnnotationFrameDistance(0.8)
# faint graticule lines in the sea only would clutter; keep ticks only

# scale bar + north arrow inside map, bottom-right (over Syria/Iraq), on a white plate
plate_x, plate_y = MX + MW - 33.5, MY + MH - 10.5
from qgis.core import QgsLayoutItemShape
pl = QgsLayoutItemShape(L); pl.setShapeType(QgsLayoutItemShape.Rectangle)
pl.setSymbol(QgsFillSymbol.createSimple({"color": "255,255,255,215", "outline_style": "no"}))
pl.attemptMove(QgsLayoutPoint(plate_x, plate_y, MM)); pl.attemptResize(QgsLayoutSize(32.5, 9.5, MM)); L.addLayoutItem(pl)
sb = QgsLayoutItemScaleBar(L); sb.setStyle("Single Box"); sb.setLinkedMap(M)
sb.setUnits(QgsUnitTypes.DistanceKilometers); sb.setUnitLabel("km"); sb.setNumberOfSegments(2); sb.setNumberOfSegmentsLeft(0)
sb.setUnitsPerSegment(100); sb.setHeight(1.0); sb.setTextFormat(txt(6, color=INK2)); sb.setLabelBarSpace(0.8)
L.addLayoutItem(sb); sb.attemptMove(QgsLayoutPoint(plate_x + 1.0, plate_y + 1.2, MM))
na = QgsLayoutItemPicture(L)
na.setPicturePath(r"C:\Program Files\QGIS 3.44.15\apps\qgis-ltr\svg\arrows\NorthArrow_11.svg")
na.attemptResize(QgsLayoutSize(4.5, 7.5, MM)); na.attemptMove(QgsLayoutPoint(plate_x + 26.5, plate_y + 1.0, MM)); L.addLayoutItem(na)

# right column
RX, RW = MX + MW + 2.5, PW - (MX + MW + 2.5)
lg = QgsLayoutItemLegend(L); lg.setLinkedMap(M); lg.setAutoUpdateModel(False)
lroot = lg.model().rootGroup(); lroot.removeAllChildren(); node = lroot.addLayer(leg)
QgsLegendRenderer.setNodeLegendStyle(node, QgsLegendStyle.Hidden)
lg.setTitle("Land cover"); lg.setSymbolWidth(3.0); lg.setSymbolHeight(3.0)
for st in (QgsLegendStyle.SymbolLabel, QgsLegendStyle.Subgroup, QgsLegendStyle.Group):
    lg.rstyle(st).setTextFormat(txt(6.5))
lg.rstyle(QgsLegendStyle.Title).setTextFormat(txt(6.5, bold=True))
lg.setBoxSpace(0.5); lg.setBackgroundEnabled(False); lg.setFrameEnabled(False)
lg.setSplitLayer(False); lg.setColumnCount(1)
lg.rstyle(QgsLegendStyle.Symbol).setMargin(QgsLegendStyle.Top, 0.8)
lg.rstyle(QgsLegendStyle.Title).setMargin(QgsLegendStyle.Bottom, 1.0)
L.addLayoutItem(lg); lg.attemptMove(QgsLayoutPoint(RX, MY, MM)); lg.refresh(); lg.adjustBoxSize()
LH = 19.0                                            # legend block height (title + 4 rows at 6.5 pt), fixed
INH = 11.5                                           # inset height
lb = QgsLayoutItemLabel(L); lb.setText("Effect at h = 2\n(10⁻⁴ m³ m⁻³\nper 0.1 kPa VPD)")
lb.setTextFormat(txt(6.2)); lb.attemptMove(QgsLayoutPoint(RX, MY + LH + 2.0, MM)); lb.attemptResize(QgsLayoutSize(RW, 8.5, MM))
L.addLayoutItem(lb)
cby = MY + LH + 11.0; cbh = MY + MH - INH - 2.0 - cby
cb = QgsLayoutItemPicture(L); cb.setPicturePath(str(OUT / "qgis" / "fig1_colorbar.svg"))
cb.setResizeMode(QgsLayoutItemPicture.Zoom)
cb.attemptMove(QgsLayoutPoint(RX + 0.5, cby, MM)); cb.attemptResize(QgsLayoutSize(14, 20, MM)); L.addLayoutItem(cb)

I = QgsLayoutItemMap(L); I.setCrs(QgsCoordinateReferenceSystem("EPSG:4326")); I.setLayers([turf, other]); I.setKeepLayerSet(True)
I.attemptMove(QgsLayoutPoint(RX, MY + MH - INH, MM)); I.attemptResize(QgsLayoutSize(RW - 0.5, INH, MM))
I.zoomToExtent(QgsRectangle(10, 27, 52, 48)); I.setBackgroundColor(QColor(SEA)); I.setFrameEnabled(True)
I.setFrameStrokeColor(QColor("#6f6e69")); I.setFrameStrokeWidth(QgsLayoutMeasurement(0.2, MM)); L.addLayoutItem(I)
ov = QgsLayoutItemMapOverview("extent", I); I.overviews().addOverview(ov); ov.setLinkedMap(M)
ov.setFrameSymbol(QgsFillSymbol.createSimple({"style": "no", "outline_color": "#c0392b", "outline_width": "0.3"}))

src = QgsLayoutItemLabel(L); src.setText("Relief: ERA5-Land orography (0.1°). Boundaries, lakes: Natural Earth 1:10m (public domain). Projection: Lambert conformal conic (37°N, 41°N; 35°E).")
src.setTextFormat(txt(5.2, color=MUTED)); src.attemptMove(QgsLayoutPoint(MX, MY + MH + 6.3, MM)); src.attemptResize(QgsLayoutSize(PW - MX, 3.5, MM))
L.addLayoutItem(src)

P.layoutManager().addLayout(L)
ex = QgsLayoutExporter(L)
s = QgsLayoutExporter.ImageExportSettings(); s.dpi = 300
r1 = ex.exportToImage(str(OUT / "fig1_site_map_qgis.png"), s)
sp = QgsLayoutExporter.PdfExportSettings(); sp.dpi = 300; sp.forceVectorOutput = True
r2 = ex.exportToPdf(str(OUT / "fig1_site_map_qgis.pdf"), sp)
P.write(str(OUT / "fig1_site_map_qgis.qgz"))
print("png", r1, "pdf", r2, "sites", pts.featureCount(), "page mm", PW, round(PH, 1))
app.exitQgis()
