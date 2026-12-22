r"""Turkish project report as PDF (justified text). Content from existing files only:
PROJE_OZETI.md facts, results\figures\*.png, results\NUMBERS.csv, references\reference_list_2026-11-30.txt.
Usage: py scripts\make_report_pdf.py <project_root> <out.pdf>
"""
import sys, re
from pathlib import Path
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether)

root = Path(sys.argv[1]); out = Path(sys.argv[2])
pdfmetrics.registerFont(TTFont("Arial", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", r"C:\Windows\Fonts\arialbd.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Italic", r"C:\Windows\Fonts\ariali.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Italic", boldItalic="Arial-Bold")
INK = colors.HexColor("#0b0b0b"); INK2 = colors.HexColor("#52514e"); RULE = colors.HexColor("#c3c2b7")
B = ParagraphStyle("b", fontName="Arial", fontSize=10, leading=14.2, alignment=TA_JUSTIFY, textColor=INK, spaceAfter=6)
BL = ParagraphStyle("bl", parent=B, leftIndent=12, bulletIndent=2, spaceAfter=3)
H1 = ParagraphStyle("h1", fontName="Arial-Bold", fontSize=13, leading=17, textColor=INK, spaceBefore=12, spaceAfter=6)
H2 = ParagraphStyle("h2", fontName="Arial-Bold", fontSize=11, leading=15, textColor=INK, spaceBefore=8, spaceAfter=4)
TT = ParagraphStyle("t", fontName="Arial-Bold", fontSize=17, leading=22, alignment=TA_CENTER, textColor=INK, spaceAfter=6)
ST = ParagraphStyle("s", fontName="Arial", fontSize=10, leading=14, alignment=TA_CENTER, textColor=INK2, spaceAfter=14)
CAP = ParagraphStyle("c", fontName="Arial", fontSize=8.5, leading=11.5, alignment=TA_JUSTIFY, textColor=INK2, spaceBefore=3, spaceAfter=12)
SM = ParagraphStyle("sm", fontName="Arial", fontSize=8, leading=10.5, alignment=TA_JUSTIFY, textColor=INK, spaceAfter=3)
TC = ParagraphStyle("tc", fontName="Arial", fontSize=8, leading=10, textColor=INK)
W = A4[0] - 4 * cm
S = []
p = lambda t, st=B: S.append(Paragraph(t, st))
bl = lambda items: [S.append(Paragraph(i, BL, bulletText="•")) for i in items]

p("Türkiye'de Atmosferik Kuraklığın (VPD) Toprak Nemine Etkisi", TT)
p("Proje raporu: veri, yöntemler, aşamalar ve bulgular · 30 Kasım 2026<br/>Bu belge bir proje raporudur, makale metni değildir. Tüm sayılar sonuç tablolarından alınmıştır (results\\NUMBERS.csv).", ST)

p("1. Araştırma sorusu", H1)
p("Atmosferik kuraklık, yani buhar basıncı açığı (VPD) arttığında, sonraki haftalarda kök bölgesi toprak nemi (0–100 cm) ne kadar değişir? "
  "Bu duyarlılık arazi örtüsüne, iklime ve zamana (1965–1994 ile 1995–2024) göre farklılaşır mı? Çalışma, kalıcı atmosferik dolaşımın "
  "yol açabileceği karıştırıcı etkiyi açıkça kontrol eden nedensel çıkarım yöntemleriyle bu soruları yanıtlamayı amaçlar.")

p("2. Kullanılan veriler", H1)
rows = [["Veri", "Kaynak", "Kapsam", "Hacim"],
        ["ERA5-Land nokta zaman serileri", "Copernicus CDS", "66 nokta (60 + 6 pilot), 1958–2024, saatlik, 13 değişken", "Nokta başına 587.328 saat; ~38,8 milyon satır; ham ~3,6 GB"],
        ["ESA CCI SM COMBINED v09.2", "CEDA açık arşivi", "1978–2024, günlük, 0,25°", "16.863 global dosya (~18 GB indirildi, işlendikten sonra silindi)"],
        ["ERA5-Land orografi", "ECMWF", "Global 0,1°", "52 MB"],
        ["Nokta listesi", "Önceden kayıtlı", "20 tarım, 20 orman, 20 çayır/çalı", "data\\points_batch1.csv"],
        ["Sentetik test verisi", "Koordinatör (simülasyon)", "12 tekrar", "Yalnızca yöntem testi"]]
t = Table([[Paragraph(c, TC) for c in r] for r in rows], colWidths=[3.6 * cm, 2.8 * cm, 4.6 * cm, W - 11 * cm])
t.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, 0), "Arial-Bold"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, INK2),
                       ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 3)]))
S.append(t); S.append(Spacer(1, 8))
p("ERA5-Land değişkenleri: 2 m sıcaklık, 2 m çiy noktası sıcaklığı, yüzey basıncı, toplam yağış, yüzeye inen güneş radyasyonu, dört katman toprak nemi, "
  "10 m rüzgârın u ve v bileşenleri, kar yağışı ve kar derinliği. Diskte ~7,3 GB ham ve ~1,7 GB işlenmiş veri bulunmaktadır; ham veri hariç tüm proje "
  "Google Drive'a yedeklenmiş ve SHA256 sağlama toplamlarıyla doğrulanmıştır.")

p("3. Veri işleme", H1)
bl(["Veriler Copernicus CDS API'si ile indirilmiş (üç paralel istek, kaldığı yerden devam, hata durumunda yeniden deneme), ZIP arşivlerinden çıkarılıp nokta başına saatlik tablolara dönüştürülmüştür. Kalite kontrolünde hiçbir noktada eksik ya da tekrarlanan zaman adımı bulunmamıştır.",
    "Saatlik veriler sabit yerel güne (UTC+2) göre günlüğe toplanmıştır; bir günün geçerli sayılması için en az 20 saat gerekir. VPD, FAO-56/Tetens formülüyle [es = 0,6108·exp(17,27·T/(T+237,3)) kPa] her saat için hesaplanıp günlük ortalaması alınmıştır.",
    "Kök bölgesi nemi, katman kalınlıklarıyla ağırlıklandırılarak hesaplanmıştır: RZSM = (7·SM1 + 21·SM2 + 72·SM3)/100.",
    "Anomaliler 1981–2010 dönemi yılın-günü klimatolojisine göre (31 günlük dairesel yumuşatma) günlük olarak hesaplanmış, ardından Pazar günü biten haftalara (en az 6 geçerli gün) ortalanmıştır. Nokta başına yaklaşık 3.496 hafta elde edilmiştir.",
    "Uydu verisinde yalnızca kalite bayrağı sıfır olan gözlemler kullanılmış; 1991–2020 klimatolojisi ve haftada en az 3 geçerli gün koşulu uygulanmıştır."])

p("4. Yöntemler", H1)
p("<b>Ana tahmin yöntemi:</b> Double/Debiased Machine Learning (DML), kısmen doğrusal model. Etki (θ), t haftasındaki VPD anomalisinin t+h haftasındaki kök "
  "bölgesi nemi anomalisine etkisidir (h = 1, 2, 4, 8, 12 hafta); birimi 0,1 kPa VPD başına m³ m⁻³'tür. Karıştırıcılar olarak t anındaki yağış, radyasyon ve "
  "rüzgâr; altı değişkenin 1–4 hafta gecikmeleri; mevsimsel terimler ve doğrusal trend kullanılmıştır.")
p("<b>Tanım B (birincil tasarım):</b> t+1 ile t+h arasındaki her haftanın yağış, radyasyon, rüzgâr ve VPD değerleri de ayrıca kontrol edilir. Bunun nedeni, kalıcı hava "
  "sistemlerinin hem bugünkü VPD'yi hem de sonraki haftaların hava koşullarını etkilemesidir; bunu kontrol etmeyen naif tasarım yanlı, hatta ters işaretli "
  "sonuçlar üretir. Bu durum hem pilot analizde hem de gerçek etkinin bilindiği sentetik testte gösterilmiştir.")
bl(["Öğreniciler: doğrusal model + LightGBM (birincil) ve elastic net (karşılaştırma).",
    "Zaman serisine uygun çapraz doğrulama: beş ardışık blok; test bloğunun iki yanından h+8 hafta çıkarılır (purge).",
    "Standart hatalar: Newey–West HAC (gecikme h+4).",
    "Pilot aşamada PCMCI+ ile nedensel ağ keşfi.",
    "Noktalar arası model: standartlaştırılmış etki ~ arazi sınıfı (+ ortalama VPD, yağış, nem ve yükseklik); ağırlıklı (1/SE²) ve ağırlıksız en küçük kareler, HC3 standart hata.",
    "Dönem karşılaştırması (H6): iki 30 yıllık dönem ayrı ayrı tahmin edilmiş; işaret testi, Wilcoxon testi ve ters-varyans birleşik fark; Benjamini–Hochberg FDR düzeltmesi (24 birincil test).",
    "Uydu kontrolü: aynı tasarım, çıktı olarak ESA CCI uydu nemi; ERA5-Land ile aynı haftalarda karşılaştırma ve örneklem kontrolü.",
    "Toplam yaklaşık 13.000 DML model tahmini yapılmıştır."])

p("5. Aşamalar", H1)
ph = [["#", "Tarih", "Aşama", "Sonuç"],
      ["1", "28.11", "CDS bağlantısı, 6 pilot noktanın indirilmesi", "6/6 başarılı"],
      ["2", "28.11", "Saatlik tablolar ve kalite kontrolü", "Eksik/tekrar yok"],
      ["3", "28.11", "Pilot analiz (PCMCI+, DML)", "Kar değişkeni yanlış alarmı düzeltildi"],
      ["4", "28.11", "Gelecek zorlama duyarlılığı, tanım B", "Naif tasarımdaki pozitif etkiler kayboldu"],
      ["5", "28.11", "60 noktalık önceden kayıtlı liste, indirme ve analiz", "60/60, indirme 28 dakika"],
      ["6", "28–29.11", "ESA CCI indirme ve analizi", "61 nokta; 5 kıyı noktası denize düştü"],
      ["7", "29.11", "Sapma (sahip onaylı): en yakın kara hücresi", "5 noktanın 3'ü kurtarıldı"],
      ["8", "29.11", "Önceden kayıtlı A (uydu örneklem) ve B (iklim/arazi)", "Tamamlandı"],
      ["9", "30.11", "Önceden kayıtlı H6 (dönem karşılaştırması)", "Tamamlandı"],
      ["10", "30.11", "Tekrarlanabilirlik paketi, yedek, sayı sayfası, 73 DOI, şekiller", "Tamamlandı"]]
t = Table([[Paragraph(c, TC) for c in r] for r in ph], colWidths=[0.7 * cm, 1.6 * cm, 7.6 * cm, W - 9.9 * cm])
t.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, 0), "Arial-Bold"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, INK2),
                       ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
S.append(t)

p("6. Ana bulgular", H1)
bl(["<b>Tutarlı negatif etki (ERA5-Land içinde güçlü kanıt):</b> h = 2 haftada 60 noktanın 59'unda etki negatiftir ve 55 noktada p &lt; 0,05'tir. Medyan etki −0,00038 m³ m⁻³ / 0,1 kPa, yani 1 standart sapmalık VPD artışı başına yaklaşık −0,03 standart sapma nem. Etki küçük fakat sistematiktir.",
    "<b>Duyarlılığı iklim açıklıyor, arazi örtüsü değil:</b> Yalnızca arazi sınıfıyla kurulan modelde orman farklı görünürken, ortalama VPD, yağış, nem ve yükseklik eklendiğinde bu fark ortadan kalkar (R² 0,10 → 0,70). Kurak yerlerde etki zayıf, yüksek rakımlı yerlerde güçlüdür.",
    "<b>Son 30 yılda etki zayıflamıştır (H6):</b> h = 2'de medyan etki −0,00048'den −0,00031'e inmiştir; FDR düzeltmesinden sonra da anlamlıdır. Aynı dönemde VPD hem yükselmiş (+0,09 kPa) hem de daha değişken hâle gelmiştir; bu durum yorumda dikkat gerektirir.",
    "<b>Yöntem bulgusu:</b> Naif tasarım yanlış işaretli sonuçlar vermektedir (h = 4'te 60 noktanın 27'sinde pozitiften negatife dönüş). Tanım B sentetik testte gerçek değeri bulmakta (yanlılık ≈ 0, kapsama 0,75–1,00), naif tasarımın kapsaması ise sıfırdır.",
    "<b>Uydu doğrulaması zayıftır:</b> ESA CCI ile model arasındaki nokta bazında uyum düşüktür (Spearman ρ ≈ 0,10). Bu fark, hafta seçiminden kaynaklanmamaktadır ve makalede açık bir sınırlılık olarak yazılmalıdır."])

p("7. Şekiller", H1)
caps = {"fig1_site_map": "Şekil 1. 60 önceden kayıtlı noktanın h = 2 haftadaki etkiye göre renklendirilmiş haritası. İşaret şekli arazi sınıfını, içi beyaz işaretler p ≥ 0,05 olan noktaları (5 nokta) gösterir.",
        "fig2_design_comparison": "Şekil 2. Nokta bazında naif (original) tasarım ile tanım B tahminlerinin karşılaştırması (h = 2 ve h = 4). Koyu çerçeveli işaretler iki tasarım arasında işaret değiştiren noktalardır (h = 2'de 21, h = 4'te 29).",
        "fig3_horizon_profile": "Şekil 3. Tanım B ile tahmin edilen etkinin ufka göre medyanı ve çeyrekler arası aralığı (60 nokta) ile negatif etkili nokta yüzdesi; her öğrenici ayrı çizgiyle.",
        "fig4_climate_controls": "Şekil 4. h = 2'deki standartlaştırılmış etkinin ortalama VPD ve yüksekliğe göre dağılımı. Arazi ve iklim değişkenlerini içeren ağırlıklı modelde z(VPD) = +0,0059 ve z(yükseklik) = −0,0089 (her ikisi p < 0,001); R² = 0,70.",
        "fig5_H6_periods": "Şekil 5. 1965–1994 ve 1995–2024 dönemlerindeki etkiler (h = 2 ve h = 4) ile nokta bazında farkın dağılımı. 1:1 çizgisinin üzerindeki noktalarda etki son dönemde daha zayıftır (h = 2'de 47, h = 4'te 42 nokta).",
        "fig6_cci_vs_era5": "Şekil 6. ESA CCI uydu nemiyle elde edilen etkinin, aynı haftalarda ERA5-Land yüzey katmanı (SM1) ile elde edilen etkiye karşı dağılımı. Uyum zayıftır (Spearman ρ: h = 2'de 0,10, h = 4'te 0,15; n = 64).",
        "figS1_synthetic_benchmark": "Ek Şekil S1. Sentetik test (simüle veri, 12 tekrar): naif tasarım ve tanım B için yanlılık ve %95 güven aralığı kapsaması. Düz çizgi doğrusal model + LightGBM, kesikli çizgi elastic net."}
for k, cap in caps.items():
    f = root / "results" / "figures" / f"{k}.png"
    if not f.exists():
        continue
    from PIL import Image as PI
    w0, h0 = PI.open(f).size
    S.append(KeepTogether([Image(str(f), width=W, height=W * h0 / w0), Paragraph(cap, CAP)]))

p("8. Ana sayılar (birincil analizler)", H1)
N = pd.read_csv(root / "results" / "NUMBERS.csv")
sel = N[(N.status == "primary") & N.section.isin(["batch1", "climate_lc", "H6"]) & ~N.evidence.isin(["descriptive only"])]
rows = [["Kayıt", "Değer", "n", "Kanıt"]] + [[r.label, r.value, "" if pd.isna(r.n) else int(r.n), r.evidence] for r in sel.itertuples()]
t = Table([[Paragraph(str(c), TC) for c in r] for r in rows], colWidths=[6.2 * cm, 6.0 * cm, 1.0 * cm, W - 13.2 * cm], repeatRows=1)
t.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, 0), "Arial-Bold"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, INK2),
                       ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
S.append(t)
p("Etki birimi: 0,1 kPa VPD anomalisi başına m³ m⁻³; standartlaştırılmış etki: VPD'nin 1 standart sapması başına nemin standart sapması. Kanıt etiketleri sabit kurallarla atanmıştır (results\\NUMBERS.md). Noktalar mekânsal olarak bağımsız olmadığından testler iyimserdir.", CAP)

p("9. Sınırlılıklar", H1)
bl(["ERA5-Land bir model çıktısıdır (HTESSEL arazi yüzeyi modeli); bulgular modelin VPD'ye tepkisini yansıtır.",
    "Sulama modellenmemektedir; sulanan tarım alanları yağışa dayalı gibi davranır.",
    "Noktalar mekânsal olarak bağımsız değildir; testler ve birleşik standart hatalar iyimserdir.",
    "Çok sayıda ufuk, tasarım ve öğrenici nedeniyle çoklu test söz konusudur; bu nedenle önceden belirlenmiş birincil analizler esas alınmıştır.",
    "Arazi sınıfları WorldCover'dan alınmıştır; ERA5-Land ise kendi arazi örtüsü haritasını kullanır.",
    "ESA CCI yalnızca üst 2–5 cm'yi temsil eder; kış ve yoğun orman dönemlerinde veri eksiktir."])

p("10. Dergi değerlendirmesi (görüş)", H1)
p("Journal of Hydrology için makul, orta düzeyde bir kabul şansı öngörülmektedir; bu bir tahmindir. Konu derginin kapsamındadır, veri seti büyük ve uzundur, "
  "yöntem şeffaf ve titizdir. Hakemlerin olası soruları: sonucun model içi olması, uydu doğrulamasının zayıflığı, etkinin küçüklüğü ve sulamanın modellenmemesi. "
  "Şansı artırmak için dürüst bir çerçeve, kapak mektubunda yöntemsel katkının öne çıkarılması ve pratik önem paragrafı önerilir. Alternatifler: Hydrology and "
  "Earth System Sciences, Journal of Hydrometeorology ve Water (MDPI). Son karar yazara ve danışmanına aittir.")

p("11. Tekrarlanabilirlik", H1)
p("Proje klasöründe tüm analizi baştan çalıştıran run_all.ps1, README_REPRO.md, tablo–betik–protokol eşlemesi (results\\INDEX.md), paket sürümleri ve SHA256 "
  "sağlama toplamları (env\\), önceden kayıtlar ve sapma kayıtları (logs\\), 194 kayıtlı sayı sayfası (results\\NUMBERS.md) ve Crossref ile doğrulanmış 73 kaynak "
  "(references\\) bulunmaktadır.")

S.append(PageBreak()); p("Kaynaklar (Crossref ile doğrulanmış, 73)", H1)
for line in (root / "references" / "reference_list_2026-11-30.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    line = re.sub(r"[‐‑]", "-", line).replace("̇", "")
    parts = [x.strip() for x in line.split("|")]
    rid, auth, yr, title, jr, vi, pg = parts[:7]; doi = parts[8].replace("doi:", "")
    txt = f"{auth} ({yr}). {title}. <i>{jr}</i>" + (f", {vi}" if vi else "") + (f", {pg}" if pg else "") + f". https://doi.org/{doi}"
    S.append(Paragraph(txt.replace("&amp;", "&").replace("&", "&amp;").replace("<i>", "\x00").replace("</i>", "\x01")
                       .replace("<", "&lt;").replace(">", "&gt;").replace("\x00", "<i>").replace("\x01", "</i>"), SM))


def footer(c, d):
    c.saveState(); c.setFont("Arial", 8); c.setFillColor(INK2)
    c.drawString(2 * cm, 1.2 * cm, "VPD → toprak nemi, Türkiye · proje raporu · 30.11.2026")
    c.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"{d.page}"); c.restoreState()


doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm, bottomMargin=2 * cm,
                        title="VPD - toprak nemi, Türkiye: proje raporu", author="")
doc.build(S, onFirstPage=footer, onLaterPages=footer)
print(out, out.stat().st_size)
