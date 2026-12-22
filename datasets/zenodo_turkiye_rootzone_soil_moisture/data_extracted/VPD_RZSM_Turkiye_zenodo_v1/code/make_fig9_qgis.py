r"""fig9 change maps in QGIS (same style/base layers as fig1_site_map_qgis). Run with QGIS python:
  "C:\Program Files\QGIS 3.44.15\bin\python-qgis-ltr.bat" scripts\make_fig9_qgis.py <project_root>
(a) per-site Δθ at h=2 (1995–2024 minus 1965–1994; positive = weaker response), hollow if |Δ/SE| < 1.96;
(b) per-site change in mean VPD between the periods. Inputs: data\gis\fig9_points.csv, hillshade, Natural Earth.
"""
import sys
from pathlib import Path
root = Path(sys.argv[1])
from qgis.core import (QgsApplication, QgsProject, QgsVectorLayer, QgsRasterLayer, QgsCoordinateReferenceSystem, QgsRectangle,
                       QgsCoordinateTransform, QgsPrintLayout, QgsLayoutItemMap, QgsLayoutPoint, QgsLayoutSize, QgsUnitTypes,
                       QgsLayoutItemScaleBar, QgsLayoutItemLegend, QgsLayoutItemPicture, QgsLayoutItemLabel, QgsLayoutExporter,
                       QgsFillSymbol, QgsMarkerSymbol, QgsSimpleMarkerSymbolLayerBase, QgsRuleBasedRenderer, QgsProperty,
                       QgsSymbolLayer, QgsTextFormat, QgsLayoutItemMapGrid, QgsSingleSymbolRenderer, QgsLegendStyle,
                       QgsLegendRenderer, QgsLayoutMeasurement, QgsFeature, QgsGeometry, QgsPointXY, QgsLayoutItemShape,
                       QgsSingleBandGrayRenderer, QgsContrastEnhancement)
from qgis.PyQt.QtGui import QColor, QFont, QPainter

QgsApplication.setPrefixPath(r"C:\Program Files\QGIS 3.44.15\apps\qgis-ltr", True)
app = QgsApplication([], False); app.initQgis()
P = QgsProject.instance(); P.clear()
CRS = QgsCoordinateReferenceSystem.fromProj("+proj=lcc +lat_0=39 +lon_0=35 +lat_1=37 +lat_2=41 +datum=WGS84 +units=m +no_defs"); P.setCrs(CRS)
B = root / "data" / "raw" / "boundaries"; G = root / "data" / "gis"; OUT = root / "results" / "figures"; Q = OUT / "qgis"
MM = QgsUnitTypes.LayoutMillimeters; INK, INK2, MUTED = QColor("#1f1f1d"), QColor("#52514e"), QColor("#898781"); SEA = "#d9e6ef"
FILLCOL = QgsSymbolLayer.Property.FillColor if hasattr(QgsSymbolLayer, "Property") else QgsSymbolLayer.PropertyFillColor
SH = {"cropland": (QgsSimpleMarkerSymbolLayerBase.Circle, "Cropland", 2.5), "forest": (QgsSimpleMarkerSymbolLayerBase.Square, "Forest", 2.3),
      "grass_shrub": (QgsSimpleMarkerSymbolLayerBase.Triangle, "Grass/shrub", 2.8)}


def txt(size=7, bold=False, color=INK):
    f = QgsTextFormat(); fn = QFont("Arial"); fn.setBold(bold); f.setFont(fn); f.setSize(size); f.setColor(color); return f


def fill(**kw):
    return QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({k: str(v) for k, v in kw.items()}))


def marker(shape, size, fillc="#ffffff", outline="#2b2b29", width=0.22):
    s = QgsMarkerSymbol.createSimple({"name": "circle", "size": str(size), "color": fillc, "outline_color": outline, "outline_width": str(width)})
    s.symbolLayer(0).setShape(shape); return s


cty = QgsVectorLayer(str(B / "ne_10m_admin_0_countries.geojson"), "Countries", "ogr")
other = cty.clone(); other.setName("Neighbouring countries"); other.setSubsetString("\"ADM0_A3\" <> 'TUR'")
other.setRenderer(fill(color="#e7e5df", outline_color="#bdbbb3", outline_width=0.15))
turf = cty.clone(); turf.setName("Türkiye"); turf.setSubsetString("\"ADM0_A3\" = 'TUR'"); turf.setRenderer(fill(color="#faf9f5", outline_style="no"))
turl = cty.clone(); turl.setName("Türkiye outline"); turl.setSubsetString("\"ADM0_A3\" = 'TUR'"); turl.setRenderer(fill(style="no", outline_color="#3a3a38", outline_width=0.3))
prov = QgsVectorLayer(str(B / "ne_10m_admin_1_states_provinces.geojson"), "Provinces", "ogr"); prov.setSubsetString("\"adm0_a3\" = 'TUR'")
prov.setRenderer(fill(style="no", outline_color="#b3b1aa", outline_width=0.1))
lakes = QgsVectorLayer(str(B / "ne_10m_lakes.geojson"), "Lakes", "ogr"); lakes.setRenderer(fill(color=SEA, outline_color="#b7c9d6", outline_width=0.08))
hs = QgsRasterLayer(str(G / "hillshade_tr.tif"), "Relief")
r = QgsSingleBandGrayRenderer(hs.dataProvider(), 1); ce = QgsContrastEnhancement(hs.dataProvider().dataType(1))
ce.setContrastEnhancementAlgorithm(QgsContrastEnhancement.StretchToMinimumMaximum); ce.setMinimumValue(120); ce.setMaximumValue(225)
r.setContrastEnhancement(ce); r.setOpacity(0.75); hs.setRenderer(r); hs.setBlendMode(QPainter.CompositionMode_Multiply)
uri = f"file:///{(G / 'fig9_points.csv').as_posix()}?delimiter=,&xField=lon&yField=lat&crs=EPSG:4326&field=sig:integer"


def sites(name, field, hollow):
    lyr = QgsVectorLayer(uri, name, "delimitedtext"); rr = QgsRuleBasedRenderer.Rule(None)
    for cls, (shape, lab, size) in SH.items():
        s1 = marker(shape, size); s1.symbolLayer(0).setDataDefinedProperty(FILLCOL, QgsProperty.fromField(field))
        if hollow:
            rr.appendChild(QgsRuleBasedRenderer.Rule(s1, 0, 0, f"\"lc_class\" = '{cls}' AND \"sig\" = 1", lab))
            rr.appendChild(QgsRuleBasedRenderer.Rule(marker(shape, size, "#ffffff", "#1f1f1d", 0.4), 0, 0, f"\"lc_class\" = '{cls}' AND \"sig\" = 0", lab))
        else:
            rr.appendChild(QgsRuleBasedRenderer.Rule(s1, 0, 0, f"\"lc_class\" = '{cls}'", lab))
    lyr.setRenderer(QgsRuleBasedRenderer(rr)); return lyr


pd_ = sites("Sites: change in effect", "fill_d", True)
pv_ = sites("Sites: change in mean VPD", "fill_v", False)
leg = QgsVectorLayer("Point?crs=EPSG:4326&field=k:string", "Legend", "memory"); pr = leg.dataProvider(); feats = []
for k in ["cropland", "forest", "grass_shrub", "ns"]:
    f = QgsFeature(leg.fields()); f.setAttribute("k", k); f.setGeometry(QgsGeometry.fromPointXY(QgsPointXY(0, 0))); feats.append(f)
pr.addFeatures(feats); lr = QgsRuleBasedRenderer.Rule(None)
for cls, (shape, lab, size) in SH.items():
    lr.appendChild(QgsRuleBasedRenderer.Rule(marker(shape, size, "#c3c2b7"), 0, 0, f"\"k\" = '{cls}'", lab))
lr.appendChild(QgsRuleBasedRenderer.Rule(marker(QgsSimpleMarkerSymbolLayerBase.Circle, 2.5, "#ffffff", "#1f1f1d", 0.4), 0, 0, "\"k\" = 'ns'", "n.s. in (a)"))
leg.setRenderer(QgsRuleBasedRenderer(lr))
for lyr in [other, turf, hs, lakes, prov, turl, pd_, pv_, leg]:
    if not lyr.isValid():
        raise SystemExit(f"invalid layer {lyr.name()}")
    P.addMapLayer(lyr)
BASE = [turl, prov, lakes, hs, turf, other]

L = QgsPrintLayout(P); L.initializeDefaults(); L.setName("Figure 9")
ext = QgsCoordinateTransform(QgsCoordinateReferenceSystem("EPSG:4326"), CRS, P).transformBoundingBox(QgsRectangle(25.6, 35.75, 45.1, 42.3))
MX, MW = 9.0, 141.0; MH = MW * ext.height() / ext.width(); GAP = 9.0
Y0 = 5.0; Y1 = Y0 + MH + GAP; PW, PH = 175.0, Y1 + MH + 10.5
L.pageCollection().page(0).setPageSize(QgsLayoutSize(PW, PH, MM))
RX, RW = MX + MW + 2.5, PW - (MX + MW + 2.5)


def mapitem(y, layers, label):
    M = QgsLayoutItemMap(L); M.setCrs(CRS); M.setLayers(layers); M.setKeepLayerSet(True)
    M.attemptMove(QgsLayoutPoint(MX, y, MM)); M.attemptResize(QgsLayoutSize(MW, MH, MM)); M.zoomToExtent(ext)
    M.setBackgroundColor(QColor(SEA)); M.setFrameEnabled(True); M.setFrameStrokeColor(QColor("#6f6e69")); M.setFrameStrokeWidth(QgsLayoutMeasurement(0.25, MM))
    L.addLayoutItem(M)
    g = QgsLayoutItemMapGrid("graticule", M); M.grids().addGrid(g)
    g.setCrs(QgsCoordinateReferenceSystem("EPSG:4326")); g.setIntervalX(2); g.setIntervalY(1); g.setStyle(QgsLayoutItemMapGrid.FrameAnnotationsOnly)
    g.setAnnotationEnabled(True); g.setAnnotationTextFormat(txt(6.3, color=INK2)); g.setAnnotationFormat(QgsLayoutItemMapGrid.CustomFormat)
    g.setAnnotationExpression("CASE WHEN @grid_axis = 'x' THEN to_string(@grid_number) || '°E' ELSE to_string(@grid_number) || '°N' END")
    for side in (QgsLayoutItemMapGrid.Left, QgsLayoutItemMapGrid.Bottom):
        g.setAnnotationPosition(QgsLayoutItemMapGrid.OutsideMapFrame, side)
    for side in (QgsLayoutItemMapGrid.Right, QgsLayoutItemMapGrid.Top):
        g.setAnnotationDisplay(QgsLayoutItemMapGrid.HideAll, side)
    g.setAnnotationDirection(QgsLayoutItemMapGrid.Vertical, QgsLayoutItemMapGrid.Left)
    g.setFrameStyle(QgsLayoutItemMapGrid.ExteriorTicks); g.setFrameWidth(0.9); g.setFramePenSize(0.25); g.setFramePenColor(QColor("#6f6e69")); g.setAnnotationFrameDistance(0.8)
    t = QgsLayoutItemLabel(L); t.setText(label); t.setTextFormat(txt(7, bold=True)); t.attemptMove(QgsLayoutPoint(MX, y - 4.6, MM))
    t.attemptResize(QgsLayoutSize(MW, 4.2, MM)); L.addLayoutItem(t)
    return M


MA = mapitem(Y0, [pd_] + BASE, "(a) Change in the h = 2 effect, 1995–2024 minus 1965–1994 (positive = weaker drying response)")
MB = mapitem(Y1, [pv_] + BASE, "(b) Change in mean VPD, 1995–2024 minus 1965–1994")


def cbar(y, svg, text):
    lb = QgsLayoutItemLabel(L); lb.setText(text); lb.setTextFormat(txt(6.2)); lb.attemptMove(QgsLayoutPoint(RX, y, MM)); lb.attemptResize(QgsLayoutSize(RW, 8.5, MM)); L.addLayoutItem(lb)
    cb = QgsLayoutItemPicture(L); cb.setPicturePath(str(Q / svg)); cb.setResizeMode(QgsLayoutItemPicture.Zoom)
    cb.attemptMove(QgsLayoutPoint(RX + 0.5, y + 9.0, MM)); cb.attemptResize(QgsLayoutSize(14, 22, MM)); L.addLayoutItem(cb)


cbar(Y0 + 2.0, "fig9_colorbar_delta.svg", "Δ effect at h = 2\n(10⁻⁴ m³ m⁻³\nper 0.1 kPa VPD)")
cbar(Y1 + 2.0, "fig9_colorbar_vpd.svg", "Δ mean VPD\n(kPa)")
lg = QgsLayoutItemLegend(L); lg.setLinkedMap(MA); lg.setAutoUpdateModel(False)
lroot = lg.model().rootGroup(); lroot.removeAllChildren(); node = lroot.addLayer(leg); QgsLegendRenderer.setNodeLegendStyle(node, QgsLegendStyle.Hidden)
lg.setTitle("Land cover"); lg.setSymbolWidth(3.0); lg.setSymbolHeight(3.0)
for st in (QgsLegendStyle.SymbolLabel, QgsLegendStyle.Subgroup, QgsLegendStyle.Group):
    lg.rstyle(st).setTextFormat(txt(6.3))
lg.rstyle(QgsLegendStyle.Title).setTextFormat(txt(6.3, bold=True)); lg.rstyle(QgsLegendStyle.Symbol).setMargin(QgsLegendStyle.Top, 0.7)
lg.setBackgroundEnabled(False); lg.setFrameEnabled(False); L.addLayoutItem(lg); lg.attemptMove(QgsLayoutPoint(RX, Y0 + 35.0, MM))
# shared scale bar + north arrow on panel (b)
px, py = MX + MW - 33.5, Y1 + MH - 10.5
pl = QgsLayoutItemShape(L); pl.setShapeType(QgsLayoutItemShape.Rectangle); pl.setSymbol(QgsFillSymbol.createSimple({"color": "255,255,255,215", "outline_style": "no"}))
pl.attemptMove(QgsLayoutPoint(px, py, MM)); pl.attemptResize(QgsLayoutSize(32.5, 9.5, MM)); L.addLayoutItem(pl)
sb = QgsLayoutItemScaleBar(L); sb.setStyle("Single Box"); sb.setLinkedMap(MB); sb.setUnits(QgsUnitTypes.DistanceKilometers); sb.setUnitLabel("km")
sb.setNumberOfSegments(2); sb.setNumberOfSegmentsLeft(0); sb.setUnitsPerSegment(100); sb.setHeight(1.0); sb.setTextFormat(txt(6, color=INK2)); sb.setLabelBarSpace(0.8)
L.addLayoutItem(sb); sb.attemptMove(QgsLayoutPoint(px + 1.0, py + 1.2, MM))
na = QgsLayoutItemPicture(L); na.setPicturePath(r"C:\Program Files\QGIS 3.44.15\apps\qgis-ltr\svg\arrows\NorthArrow_11.svg")
na.attemptResize(QgsLayoutSize(4.5, 7.5, MM)); na.attemptMove(QgsLayoutPoint(px + 26.5, py + 1.0, MM)); L.addLayoutItem(na)
src = QgsLayoutItemLabel(L); src.setText("Relief: ERA5-Land orography (0.1°). Boundaries, lakes: Natural Earth 1:10m (public domain). Lambert conformal conic (37°N, 41°N; 35°E). Hollow in (a): |Δ/SE| < 1.96.")
src.setTextFormat(txt(5.2, color=MUTED)); src.attemptMove(QgsLayoutPoint(MX, Y1 + MH + 6.3, MM)); src.attemptResize(QgsLayoutSize(PW - MX, 3.5, MM)); L.addLayoutItem(src)
P.layoutManager().addLayout(L)
ex = QgsLayoutExporter(L); s = QgsLayoutExporter.ImageExportSettings(); s.dpi = 300
r1 = ex.exportToImage(str(OUT / "fig9_change_maps.png"), s)
sp = QgsLayoutExporter.PdfExportSettings(); sp.dpi = 300; sp.forceVectorOutput = True
r2 = ex.exportToPdf(str(OUT / "fig9_change_maps.pdf"), sp)
P.write(str(OUT / "fig9_change_maps.qgz"))
print("png", r1, "pdf", r2, "page", PW, round(PH, 1))
app.exitQgis()
