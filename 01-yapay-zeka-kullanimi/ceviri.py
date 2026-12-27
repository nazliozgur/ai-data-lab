"""Grafiklerin İngilizce sürümü: çizim aynı kalır, yalnız metinler ve sayı biçimi değişir."""
import re
from matplotlib.text import Text

S = "Source: Eurostat, isoc_e_aits. Financial sector excluded"
SOZLUK = {
    "Yapay Zekalı Robotta Türkiye AB'nin Önünde, Fark Küçük Şirketlerde": "Türkiye Is Ahead of the EU in AI-Enabled Robots, and the Lead Is in Small Firms",
    "Yapay zekalı robot, otonom araç veya drone kullanan şirketlerin oranı, 2026": "Share of firms using AI-enabled robots, self-driving vehicles or drones, 2026",
    "Kaynak: Eurostat, isoc_e_aits ve isoc_e_aitn. Finans sektörü hariç, sektörler 10 ve üzeri çalışan. Oran robot sayısını göstermez.\nSu ve atık yönetiminin Türkiye verisi gizli olduğu için bu sektör grafikte yer almamaktadır.": "Source: Eurostat, isoc_e_aits and isoc_e_aitn. Financial sector excluded, sectors cover 10 or more employees. The share does not show the number of robots.\nWater and waste management is left out because the figure for Türkiye is confidential.",
    "Büyük (250+)": "Large (250+)", "Orta (50-249)": "Medium (50-249)", "Küçük (10-49)": "Small (10-49)",
    "Şirket Büyüklüğüne Göre": "By Firm Size", "Sektöre Göre": "By Sector",
    "%15'in Altı": "Below 15%", "%45 ve Üzeri": "45% and above", "Veri Yok": "No data", "2022\nVeri Yok": "2022\nNo data",
    "%35-45": "35-45%", "%25-35": "25-35%", "%15-25": "15-25%",
    "10 ve üzeri çalışanı olan şirketlerde sektöre göre yapay zeka kullanım oranı, 2026": "Share of firms using AI by sector, 10 or more employees, 2026",
    "10 ve üzeri çalışanı olan şirketlerde yapay zeka kullanım oranı": "Share of firms using AI, 10 or more employees",
    "10 ve üzeri çalışanı olan şirketlerde yapay zeka kullanım oranı, 2026": "Share of firms using AI, 10 or more employees, 2026",
    "2022 İstisna Bir Yıl: Küçük Şirketlerde Uzman Oranı Eski Düzeyinde": "2022 Was an Exception: ICT Specialists in Small Firms Are Back to Earlier Levels",
    "Bilişim uzmanı çalıştıran şirketlerin oranı, 2018-2026": "Share of firms employing ICT specialists, 2018-2026",
    "2025-2026 Değişimi (Puan)": "Change 2025-2026 (Points)",
    "Türkiye'de Yapay Zeka Kullanımı\nBir Yılda Neredeyse İkiye Katlandı": "AI Use in Türkiye\nNearly Doubled in One Year",
    "Küçük Şirketler Hızlandı,\nBüyük Şirketlerle Fark Yine Açıldı": "Small Firms Sped Up,\nYet the Gap With Large Firms Widened",
    "Küçük Şirketlerin İlk Engeli Uzman,\nBüyük Şirketlerin Veri Gizliliği": "Small Firms Lack Expertise,\nLarge Firms Worry About Privacy",
    "Türkiye'de Küçük Şirketlerin İlk Engeli Uzman, Büyük Şirketlerin Veri Gizliliği": "In Türkiye, Small Firms Lack Expertise, Large Firms Worry About Privacy",
    "Türkiye'de Orta Ölçekli Şirketlerle\nBüyük Şirketlerin Farkı da Açıldı": "In Türkiye, Medium-Sized Firms\nAlso Fell Further Behind Large Ones",
    "Fark En Çok Metin Teknolojilerinde Açıldı": "The Gap Widened Most in Text Technologies",
    "Farkın Azaldığı Ülkelerde Küçük Şirketler Büyük Şirketlerden Çok Puan Kazandı": "Where the Gap Narrowed, Small Firms Gained More Points Than Large Ones",
    "Farkın Açılmasını Yalnız Büyüyen Küçük Şirketlerle Açıklamak Zor": "Firms Outgrowing the Small Group Hardly Explain the Wider Gap",
    "Her Sektörde Yapay Zeka Kullanan Şirket Var, Türkiye Hepsinde Geride": "Firms in Every Sector Use AI, and Türkiye Trails in All of Them",
    "Kuzey ve Batı Önde, Türkiye 33 Ülke İçinde 30. Sırada": "The North and West Lead, Türkiye Ranks 30th of 33 Countries",
    "Teknolojiyi kullanan şirketlerin oranı (%) ve 2023-2026 değişimi (puan)": "Share of firms using each technology (%) and change 2023-2026 (points)",
    "Şirket büyüklüğüne göre yapay zeka kullanım oranı, 2025 ve 2026": "Share of firms using AI by firm size, 2025 and 2026",
    "Şirket büyüklüğüne göre yapay zeka kullanım oranı. İçi boş işaret 2025, dolu işaret 2026.": "Share of firms using AI by firm size. Hollow marker 2025, filled marker 2026.",
    "Büyük (250+) ve küçük (10-49) şirketler arasındaki farkın\n2025-2026 değişimi. Her nokta bir ülkeyi gösterir.": "Change in the gap between large (250+) and small (10-49)\nfirms, 2025-2026. Each dot is a country.",
    "Türkiye'de yapay zekayı değerlendirmiş ancak kullanmayan\nşirketlerin belirttiği nedenler (%), 2026": "Reasons given by firms in Türkiye that considered\nAI but do not use it (%), 2026",
    "Yapay zekayı değerlendirmiş ancak kullanmayan şirketlerin belirttiği nedenler (%), 2026": "Reasons given by firms that considered AI but do not use it (%), 2026",
    "Senaryo: bir yılda üst gruba geçen küçük şirketler yine küçük grupta sayılsaydı, büyük şirketlerle fark kaç puan olurdu?": "Scenario: how wide would the gap be if small firms that moved up within a year were still counted as small?",
    "Bir Yılda Üst Gruba Geçen Şirketlerin Kalan Küçük Şirketlere Oranı": "Firms Moving Up in One Year, Relative to Remaining Small Firms",
    "Geçenlerin hepsi\nyapay zeka kullanıyorsa\n(en uç durum)": "If all of them\nuse AI\n(extreme case)",
    "Küçük Şirket (10-49)": "Small (10-49)", "Orta Ölçekli (50-249)": "Medium (50-249)", "Büyük Şirket (250+)": "Large (250+)",
    "Küçük": "Small", "Orta": "Medium", "Büyük": "Large", "Değişim": "Change", "Avrupa Birliği": "European Union",
    "Fark Azaldı": "Gap Narrowed", "Fark Açıldı": "Gap Widened", "Puan Farkı Açıldı, Kat Düştü": "Wider Gap, Lower Ratio", "İkisi de Arttı": "Both Rose", "İkisi de Azaldı": "Both Fell",
    "Puan Farkındaki Değişim": "Change in Point Gap", "Kattaki Değişim": "Change in Ratio",
    "Metin Analizi": "Text Analysis", "Metin ve Kod Üretme": "Text and Code Generation", "Ses Tanıma": "Speech Recognition", "Süreç Otomasyonu": "Process Automation",
    "Makine Öğrenmesi": "Machine Learning", "Görüntü Tanıma": "Image Recognition", "Robot ve Otonom Araç": "Robots, Self-Driving Vehicles",
    "Uzmanlık Eksikliği": "Lack of Expertise", "İşe Yaramayacağı Düşüncesi": "Not Useful for the Firm", "Mevcut Sistemlerle Uyumsuzluk": "Incompatible With Systems", "Veriye Erişim ve Veri Kalitesi": "Data Access and Quality",
    "Maliyetin Yüksek Olması": "High Costs", "Etik Kaygılar": "Ethical Concerns", "Hukuki Belirsizlik": "Legal Uncertainty", "Veri Koruma ve Gizlilik Endişesi": "Data Protection and Privacy",
    "Telekom, Yazılım ve Danışmanlık": "Telecom, Software and Consulting", "Yayıncılık ve İçerik": "Publishing and Content", "Gayrimenkul": "Real Estate", "Mesleki, Bilimsel ve Teknik": "Professional and Technical",
    "Elektrik ve Gaz": "Electricity and Gas", "İdari ve Destek Hizmetleri": "Administrative and Support", "İmalat": "Manufacturing", "Konaklama ve Yiyecek": "Accommodation and Food",
    "Toptan ve Perakende Ticaret": "Wholesale and Retail Trade", "Su ve Atık Yönetimi": "Water and Waste", "Ulaştırma ve Depolama": "Transport and Storage", "İnşaat": "Construction",
    "Almanya": "Germany", "Arnavutluk": "Albania", "Avusturya": "Austria", "Belçika": "Belgium", "Bulgaristan": "Bulgaria", "Danimarka": "Denmark", "Estonya": "Estonia", "Finlandiya": "Finland",
    "Fransa": "France", "Hollanda": "Netherlands", "Hırvatistan": "Croatia", "Kıbrıs": "Cyprus", "Letonya": "Latvia", "Litvanya": "Lithuania", "Lüksemburg": "Luxembourg", "Macaristan": "Hungary",
    "Malta": "Malta", "Norveç": "Norway", "Polonya": "Poland", "Portekiz": "Portugal", "Romanya": "Romania", "Slovakya": "Slovakia", "Slovenya": "Slovenia", "Sırbistan": "Serbia", "Yunanistan": "Greece",
    "Çekya": "Czechia", "İrlanda": "Ireland", "İspanya": "Spain", "İsveç": "Sweden", "İtalya": "Italy", "Türkiye": "Türkiye",
    "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç. 2022 yılı verisi bulunmamaktadır.\nTürkiye'deki 2024 düşüşüne ilişkin resmî bir açıklama bulunamadı.": S + ". No data for 2022.\nNo official explanation was found for the 2024 dip in Türkiye.",
    "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç, 10 ve üzeri çalışan. Görsel, video ve ses üretimi ankete 2025'te eklendiği için kapsam dışıdır.": S + ", 10 or more employees. Image, video and audio generation joined the survey in 2025 and is left out.",
    "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç.\nPuan Farkı = Büyük Şirket Oranı − Küçük Şirket Oranı   |   Kat = Büyük Şirket Oranı ÷ Küçük Şirket Oranı": S + ".\nPoint Gap = Large Firm Rate − Small Firm Rate   |   Ratio = Large Firm Rate ÷ Small Firm Rate",
    "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç, iki yılda da verisi bulunan ülkeler.\nPuan Farkı = Büyük Şirket Oranı − Orta Ölçekli Şirket Oranı": S + ", countries with data for both years.\nPoint Gap = Large Firm Rate − Medium Firm Rate",
    "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç. Ülke sınırları: Natural Earth.": S + ". Country borders: Natural Earth.",
    "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç. Türkiye karşılaştırma amacıyla eklenmiştir, Türkiye'de fark açılmıştır.": S + ". Türkiye is added for comparison; its gap widened.",
    "Kaynak: Eurostat, isoc_e_aitn. Finans sektörü hariç. Sektör verisi şirket büyüklüğüne göre ayrılmamaktadır.": "Source: Eurostat, isoc_e_aitn. Financial sector excluded. Sector data is not broken down by firm size.",
    "Kaynak: Eurostat, isoc_e_aits (2026) ve OECD (2014), Tablo 5A verileriyle yapılan varsayımsal hesap. Geçmiş geçiş hızı 2005-2011 dönemine ait\naltı yıllık orandan türetilmiştir, bankalarla kredi ilişkisi olan şirketleri kapsar ve güncel hızı göstermez.": "Hypothetical calculation based on Eurostat, isoc_e_aits (2026) and OECD (2014), Table 5A. The past rate is derived from a six-year\ntransition share for 2005-2011, covers firms with bank credit relations and does not show the current rate.",
    "Kaynak: Eurostat, isoc_ske_itspe (2018-2024, finans hariç) ve TÜİK (2026, finans dahil, içi boş işaret). Veri 2021, 2023 ve 2025 için bulunmamaktadır.\nAvrupa Birliği için 2026 verisi henüz kullanılan tabloda yer almamaktadır. Panellerin dikey ölçekleri aynıdır.": "Source: Eurostat, isoc_ske_itspe (2018-2024, finance excluded) and TurkStat (2026, finance included, hollow marker). No data for 2021, 2023 and 2025.\nThe table used has no 2026 value for the European Union yet. All panels share the same vertical scale.",
}
# Kartlardaki iki satırlık başlıkların geniş görseldeki tek satırlık hâli
SOZLUK.update({k.replace("\n", " "): v.replace("\n", " ") for k, v in list(SOZLUK.items()) if "\n" in k})


def sayi_en(s): return s.replace(",", ".")


KALIP = [
    (r"(\d+) Ülkenin (\d+)'\w+ Aynı Tablo:(\s)Puan Farkı Açıldı, Kat Düştü", r"Same Pattern in \2 of \1 Countries:\3Wider Gap, Lower Ratio"),
    (r"([\d,]+) puan   ·   ([\d,]+) kat", r"\1 points   ·   \2x"),
    (r"(\d{4}) farkı: ([\d,]+) puan", r"\1 gap: \2 points"),
    (r"Avrupa Birliği: (\S+) puan", r"European Union: \1 points"),
    (r"(Danimarka|Hollanda|Türkiye)\n%(\d+)", lambda m: SOZLUK[m[1]] + "\n" + m[2] + "%"),
    (r"Türkiye, 2005-2011\ngeçiş hızı: yaklaşık %([\d,]+)", r"Türkiye, 2005-2011\nrate: about \1%"),
    (r"Geçenlerin %([\d,]+)'ü\nyapay zeka kullanıyorsa\n\(büyük şirketler kadar\)", r"If \1% of them\nuse AI\n(same as large firms)"),
    (r"Büyük \(250\+\) ve orta ölçekli \(50-249\) şirketler arasındaki\npuan farkının 2025-2026 değişimi. Türkiye (\d+) ülke içinde (\d+). sırada.",
     r"Change in the point gap between large (250+) and medium (50-249)\nfirms, 2025-2026. Türkiye has the \2th largest increase of \1 countries."),
    (r"Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç, iki yılda da verisi bulunan ülkeler.\nKoyu noktalar: puan farkı (\d+) puandan fazla açılan, katı düşen ülkeler. Eşik bu çalışma için belirlenmiştir.",
     S + r", countries with data for both years.\nDark dots: gap widened by more than \1 points while the ratio fell. Threshold set for this study."),
    (r"Kaynak: Eurostat, isoc_e_airnus. Finans sektörü hariç, birden çok yanıt verilebilir.\nBu grubun tüm şirketler içindeki payı( \(Türkiye\))?: küçük %([\d,]+), orta ölçekli %([\d,]+), büyük %([\d,]+).",
     r"Source: Eurostat, isoc_e_airnus. Financial sector excluded, multiple answers possible.\nThis group's share of all firms in Türkiye: small \2%, medium \3%, large \4%."),
]


URETILEN = set()                 # aynı etiketin ikinci kez çevrilmesini önler


def cevir(s):
    if not s.strip() or s in URETILEN: return s
    y = _cevir(s)
    URETILEN.add(y)
    return y


def _cevir(s):
    if s in SOZLUK: return SOZLUK[s]
    if s == s.upper() and s.startswith("AI DATA LAB") or s.startswith("Nazlı Özgür"): return s
    for k, y in KALIP:
        if re.fullmatch(k, s): return sayi_en_icinde(re.sub(k, y, s))
    if re.fullmatch(r"%[\d,]+", s): return sayi_en(s[1:]) + "%"
    if re.fullmatch(r"[+−-]?[\d,]+", s): return sayi_en(s)
    raise KeyError(f"Çevirisi olmayan metin: {s!r}")


def sayi_en_icinde(s):
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    return re.sub(r"\b([123])th largest", lambda m: {"1": "", "2": "second ", "3": "third "}[m[1]] + "largest", s)


def ingilizce(fig):
    """Figürdeki bütün metinleri İngilizceye çevirir. Sözlükte olmayan metin varsa hata verir."""
    fig.canvas.draw()
    for ax in fig.axes:
        for al, yaz in ((ax.get_xticklabels, ax.set_xticklabels), (ax.get_yticklabels, ax.set_yticklabels)):
            e = al()
            if any(t.get_text() for t in e):
                b = [(t.get_fontsize(), t.get_color(), t.get_weight()) for t in e]
                for t, (p, c, w) in zip(yaz([cevir(t.get_text()) for t in e]), b): t.set(fontsize=p, color=c, weight=w)
    tik = {id(t) for ax in fig.axes for t in [*ax.get_xticklabels(), *ax.get_yticklabels()]}
    for t in fig.findobj(Text):
        if id(t) not in tik and t.get_text().strip(): t.set_text(cevir(t.get_text()))
    return fig
