"""AI Data Lab 01: bütün grafikler. Geniş görsel ve dikey kart aynı fonksiyondan üretilir."""
from pathlib import Path
import json
import pickle
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from ceviri import ingilizce

ZEMIN, KOYU, PETROL, GRI, TURUNCU = "#FAF9F5", "#102640", "#00796E", "#51667C", "#C44020"
CIZGI, ACIK, HAFIF = "#D9DEE3", "#EDEFF0", "#B4BEC8"
RAMPA = ["#E3F0ED", "#B5D9D2", "#7DBBB1", "#3B988C", "#00655C"]
KLASOR = Path(__file__).resolve().parent
GRAFIK = KLASOR / "grafikler"

for f in (KLASOR / "yazi_tipi").glob("*.otf"):
    font_manager.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "Inter", "text.color": KOYU, "axes.labelcolor": GRI, "xtick.color": GRI, "ytick.color": KOYU,
    "figure.facecolor": ZEMIN, "axes.facecolor": "none", "savefig.facecolor": ZEMIN, "figure.dpi": 90,
    "xtick.major.size": 0, "ytick.major.size": 0, **{f"axes.spines.{k}": False for k in ("top", "right", "left", "bottom")}})


def yuzde(v): return "%" + f"{v:.1f}".replace(".", ",")
def isaretli(v): return ("+" if round(v, 1) > 0 else "−" if round(v, 1) < 0 else "") + f"{abs(v):.1f}".replace(".", ",")
def sayi(v): return f"{v:.1f}".replace(".", ",")


KUCUK_KALAN = {"ve", "ile", "ya", "da", "de", "ki", "mi", "mı", "mu", "mü", "veya"}
def baslik_yaz(s):
    """Türkçe başlık yazımı: Metin analizi -> Metin Analizi. Bağlaç ve soru eki küçük kalır."""
    def k(w, ilk):
        if not ilk and w.strip(",:?.") in KUCUK_KALAN: return w
        return {"i": "İ", "ı": "I"}.get(w[:1], w[:1].upper()) + w[1:]
    return "\n".join(" ".join(k(w, i == 0 and j == 0) for i, w in enumerate(l.split(" "))) for j, l in enumerate(s.split("\n")))


def ek(n):
    """31 -> 31'in, 19 -> 19'unda gibi ekler için bulunma hâli."""
    if n % 10: return {1: "inde", 2: "sinde", 3: "ünde", 4: "ünde", 5: "inde", 6: "sında", 7: "sinde", 8: "inde", 9: "unda"}[n % 10]
    return {0: "ında", 10: "unda", 20: "sinde", 30: "unda", 40: "ında"}[n]


def cerceve(baslik, alt, kaynak, kart=None, boyut=(11, 7), alan=None, seri="AI DATA LAB / 01"):
    """Bütün görsellerin ortak çerçevesi. kart='1/4' verilirse 1080 x 1350 dikey kart olur."""
    if kart: boyut = (9, 11.25)
    fig = plt.figure(figsize=boyut)
    h = boyut[1]
    sol, sag = (.08, .92) if kart else (.045, .965)
    y = lambda inc: 1 - inc / h                       # üstten inç cinsinden uzaklık
    b, a, k = (27, 14.5, 11) if kart else (19, 12, 9.5)
    ust = .72 if kart else .42
    fig.text(sol, y(ust), seri, color=PETROL, weight="bold", fontsize=12 if kart else 9.5, va="center")
    fig.text(sag, y(ust), "Nazlı Özgür" + (f"   {kart}" if kart else ""), color=PETROL, weight="bold",
             fontsize=12 if kart else 9.5, ha="right", va="center")
    n = baslik.count("\n") + 1
    t = ust + (.42 if kart else .3)
    baslik = baslik_yaz(baslik)
    fig.text(sol, y(t), baslik, weight="bold", fontsize=b, va="top", linespacing=1.22)
    t += n * b * 1.24 / 72 + (.2 if kart else .1)
    fig.text(sol, y(t), alt, fontsize=a, va="top", color=GRI, linespacing=1.4)
    t += (alt.count("\n") + 1) * a * 1.42 / 72
    nk = kaynak.count("\n") + 1
    fig.text(sol, (.55 if kart else .25) / h, kaynak, fontsize=k, color=GRI, va="bottom", linespacing=1.5)
    alt_sinir = (.55 if kart else .25) / h + nk * k * 1.55 / 72 / h
    fig.alan = (sol, alt_sinir, sag, y(t))            # çizim için kalan bölge
    fig.kart = bool(kart)
    return fig


def eksen(fig, sol=0, alt=0, sag=1, ust=1, bosluk=(.0, .5, .0, .3)):
    """Kalan bölgenin içine oranla eksen yerleştirir. bosluk: inç cinsinden sol, alt, sağ, üst."""
    x0, y0, x1, y1 = fig.alan
    w, h = fig.get_size_inches()
    X0, X1 = x0 + (x1 - x0) * sol + bosluk[0] / w, x0 + (x1 - x0) * sag - bosluk[2] / w
    Y0, Y1 = y0 + (y1 - y0) * alt + bosluk[1] / h, y0 + (y1 - y0) * ust - bosluk[3] / h
    return fig.add_axes([X0, Y0, X1 - X0, Y1 - Y0])


def kaydet(fig, ad):
    """Türkçe görseli grafikler/, İngilizcesini grafikler/en/ klasörüne yazar."""
    dpi = 120 if fig.kart else 170
    (GRAFIK / "en").mkdir(parents=True, exist_ok=True)
    fig.savefig(GRAFIK / f"{ad}.png", dpi=dpi)
    en = pickle.loads(pickle.dumps(fig))
    ingilizce(en).savefig(GRAFIK / "en" / f"{ad}.png", dpi=dpi)
    plt.close(en)
    return fig


# 1. Türkiye ve AB, yıllara göre
def zaman(toplam, kart=None):
    tr, ab = toplam.loc["TR"], toplam.loc["EU27_2020"]
    fig = cerceve("Türkiye'de yapay zeka kullanımı\nbir yılda neredeyse ikiye katlandı" if kart else
                  "Türkiye'de yapay zeka kullanımı bir yılda neredeyse ikiye katlandı",
                  "10 ve üzeri çalışanı olan şirketlerde yapay zeka kullanım oranı",
                  "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç. 2022 yılı verisi bulunmamaktadır.\nTürkiye'deki 2024 düşüşüne ilişkin resmî bir açıklama bulunamadı.", kart)
    ax = eksen(fig, bosluk=(.45, .85 if kart else .62, 1.75 if kart else 1.6, .45))
    f = 14 if kart else 11
    x = [2021, 2023, 2024, 2025, 2026]
    ax.fill_between(x[1:], tr.values[1:], ab.values[1:], color=PETROL, alpha=.07, lw=0)
    for v, c, ad, ust in [(ab, PETROL, "Avrupa Birliği", True), (tr, TURUNCU, "Türkiye", False)]:
        ax.plot(x[1:], v.values[1:], color=c, lw=3)
        ax.plot(x, v.values, "o", color=c, ms=10, mec=ZEMIN, mew=2)
        for i, j in zip(x[:-1], v.values[:-1]):
            ax.annotate(yuzde(j), (i, j), xytext=((-10, 12) if ust and i > 2021 else (0, 14) if ust else (0, -16)), textcoords="offset points",
                        ha="right" if ust and i > 2021 else "center", va="center", fontsize=f, color=GRI)
        ax.annotate(yuzde(v.values[-1]), (2026, v.values[-1]), xytext=(14, 4), textcoords="offset points", va="center", fontsize=f + 9, weight="bold", color=c)
        ax.annotate(ad, (2026, v.values[-1]), xytext=(14, -17 if kart else -14), textcoords="offset points", va="center", fontsize=f, color=c, weight="bold")
    ax.set(xlim=(2020.75, 2026.1), ylim=(-1.5, 36), xticks=range(2021, 2027), yticks=[0, 10, 20, 30])
    ax.set_xticklabels(["2021", "2022\nVeri Yok", "2023", "2024", "2025", "2026"], fontsize=f)
    ax.set_yticklabels(["%0", "%10", "%20", "%30"], fontsize=f, color=GRI)
    ax.grid(axis="y", color=CIZGI, lw=.8); ax.set_axisbelow(True)
    return kaydet(fig, "kart_1_turkiye_ab" if kart else "1_turkiye_ab")


# 2. Teknolojiler: ısı haritası
def turler(t, ad):
    """t: satır teknoloji, sütun (yıl, ülke)."""
    kod = (t[("2026", "EU27_2020")] - t[("2023", "EU27_2020")]).sort_values(ascending=False).index
    fig = cerceve("Fark en çok metin teknolojilerinde açıldı", "Teknolojiyi kullanan şirketlerin oranı (%) ve 2023-2026 değişimi (puan)",
                  "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç, 10 ve üzeri çalışan. Görsel, video ve ses üretimi ankete 2025'te eklendiği için kapsam dışıdır.", boyut=(11, 7))
    ax = eksen(fig, bosluk=(2.25, .2, .1, .75))
    kol = [("TR", "2023", 0), ("TR", "2026", 1), ("EU27_2020", "2023", 3.35), ("EU27_2020", "2026", 4.35)]
    sinir = [0, 3, 6, 10, 15, 100]
    for i, k in enumerate(kod):
        for u, y, x in kol:
            v = t.loc[k, (y, u)]; r = np.digitize(v, sinir) - 1
            ax.add_patch(Rectangle((x + .02, i + .04), .96, .92, fc=RAMPA[r], ec="none"))
            ax.text(x + .5, i + .5, sayi(v), ha="center", va="center", fontsize=13, weight="bold", color="white" if r >= 3 else KOYU)
        for u, x in [("TR", 2.42), ("EU27_2020", 5.77)]:
            dv = t.loc[k, ("2026", u)] - t.loc[k, ("2023", u)]
            ax.text(x, i + .5, isaretli(dv), ha="center", va="center", fontsize=12.5, color=TURUNCU if u == "TR" else PETROL, weight="bold")
    for u, y, x in kol: ax.text(x + .5, -.18, y, ha="center", va="bottom", fontsize=11, color=GRI)
    for x in (2.42, 5.77): ax.text(x, -.18, "Değişim", ha="center", va="bottom", fontsize=11, color=GRI)
    ax.text(.02, -.68, "Türkiye", fontsize=13, weight="bold", color=TURUNCU, va="bottom")
    ax.text(3.37, -.68, "Avrupa Birliği", fontsize=13, weight="bold", color=PETROL, va="bottom")
    ax.set(xlim=(0, 6.2), ylim=(len(kod), 0), xticks=[], yticks=np.arange(len(kod)) + .5)
    ax.set_yticklabels([baslik_yaz(ad[k]) for k in kod], fontsize=12)
    return kaydet(fig, "2_teknolojiler")


# 3. Büyüklük: puan farkı ve kat
def buyukluk(kucuk, orta, buyuk, kart=None):
    fig = cerceve("Küçük şirketler hızlandı,\nbüyük şirketlerle fark yine açıldı" if kart else "Küçük şirketler hızlandı, büyük şirketlerle fark yine açıldı",
                  "Şirket büyüklüğüne göre yapay zeka kullanım oranı, 2025 ve 2026",
                  "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç.\nPuan Farkı = Büyük Şirket Oranı − Küçük Şirket Oranı   |   Kat = Büyük Şirket Oranı ÷ Küçük Şirket Oranı", kart, boyut=(11, 7.2))
    f = 13.5 if kart else 11.5
    mx = 78
    for n, (u, ad, c) in enumerate([("TR", "Türkiye", TURUNCU), ("EU27_2020", "Avrupa Birliği", PETROL)]):
        if kart: ax = eksen(fig, alt=.5 * (1 - n), ust=1 - .5 * n - (.06 if n == 0 else .0), bosluk=(.7, .25, .1, .55))
        else: ax = eksen(fig, sol=.52 * n, sag=.48 + .52 * n, bosluk=(.6, .3, .0, .95))
        for i, y in enumerate(["2025", "2026"]):
            k, o, b = kucuk.loc[u, y], orta.loc[u, y], buyuk.loc[u, y]
            dolu = y == "2026"
            ax.plot([k, b], [i, i], color=CIZGI, lw=7, solid_capstyle="round", zorder=1)
            ax.scatter(k, i, s=190, marker="o", fc=c if dolu else ZEMIN, ec=c, lw=2.4, zorder=3)
            ax.scatter(b, i, s=175, marker="s", fc=c if dolu else ZEMIN, ec=c, lw=2.4, zorder=3)
            ax.text(k, i - .2, yuzde(k), ha="center", va="bottom", fontsize=f, weight="bold")
            ax.text(b, i - .2, yuzde(b), ha="center", va="bottom", fontsize=f, weight="bold")
            ax.scatter(o, i, s=120, marker="D", fc=c if dolu else ZEMIN, ec=c, lw=2, zorder=2)
            ax.text(o, i + .13, yuzde(o), ha="center", va="top", fontsize=f - 1.5, color=GRI)
            ax.text((k + b) / 2 if u != "TR" else b + 4, i + .34 if u != "TR" else i, f"{sayi(b - k)} puan   ·   {sayi(b / k)} kat",
                    ha="center" if u != "TR" else "left", va="top" if u != "TR" else "center", fontsize=f + (1 if kart else 0), color=c, weight="bold")
        ax.set(xlim=(0, mx), ylim=(1.72, -.5), yticks=[0, 1], xticks=[])
        ax.set_yticklabels(["2025", "2026"], fontsize=f)
        ax.text(-.09, 1.05, ad, transform=ax.transAxes, fontsize=f + 3.5, weight="bold", color=c)
    x0, _, x1, y1 = fig.alan; h = fig.get_size_inches()[1]
    isa = [Line2D([], [], ls="", marker="o", mfc=GRI, mec=GRI, ms=9.5, label="Küçük Şirket (10-49)")]
    isa.append(Line2D([], [], ls="", marker="D", mfc=GRI, mec=GRI, ms=8, label="Orta Ölçekli (50-249)"))
    isa.append(Line2D([], [], ls="", marker="s", mfc=GRI, mec=GRI, ms=9.5, label="Büyük Şirket (250+)"))
    fig.legend(handles=isa, frameon=False, ncols=3, loc="upper left", bbox_to_anchor=(x0 - .012, y1 - .02 / h), fontsize=f - (1 if kart else .5), handletextpad=.2, columnspacing=1.2)
    return kaydet(fig, "kart_2_kucuk_buyuk" if kart else "3_kucuk_orta_buyuk")


# 4. Ülkeler: iki ölçünün değişimi
def ulkeler(z, AD, esik=2.0, kart=None, etiket=("TR", "RS", "NL", "PL", "LU")):
    ters = (z.dp > esik + 1e-9) & (z.dr < 0)
    n, m = len(z), int(ters.sum())
    fig = cerceve(f"{n} ülkenin {m}'{ek(m)} aynı tablo:\npuan farkı açıldı, kat düştü" if kart else f"{n} ülkenin {m}'{ek(m)} aynı tablo: puan farkı açıldı, kat düştü",
                  "Büyük (250+) ve küçük (10-49) şirketler arasındaki farkın\n2025-2026 değişimi. Her nokta bir ülkeyi gösterir.",
                  f"Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç, iki yılda da verisi bulunan ülkeler.\nKoyu noktalar: puan farkı {esik:.0f} puandan fazla açılan, katı düşen ülkeler. Eşik bu çalışma için belirlenmiştir.", kart, boyut=(11, 8.2))
    f = 13 if kart else 11
    ax = eksen(fig, bosluk=(.5, 1.0 if kart else .85, .05, .55))
    xa, xb = np.floor(z.dp.min()) - 1.5, np.ceil(z.dp.max()) + 2
    ya, yb = np.floor(z.dr.min() * 2) / 2 - .4, max(1.35, z.dr.max() + .5)
    ax.add_patch(Rectangle((xa, ya), xb - xa, yb - ya, fc="white", ec="none", zorder=0))
    ax.add_patch(Rectangle((esik, ya), xb - esik, -ya, fc="#E6EAEE", ec="none", zorder=1))
    ax.axhline(0, color=GRI, lw=1, zorder=2); ax.axvline(0, color=GRI, lw=1, zorder=2)
    kw = dict(fontsize=f, color=GRI, style="normal", zorder=3)
    ax.text(xb - .25, ya + .1, baslik_yaz("Puan farkı açıldı, kat düştü"), ha="right", va="bottom", **{**kw, "color": KOYU, "weight": "bold"})
    ax.text(xa + .25, ya + .1, baslik_yaz("İkisi de azaldı"), ha="left", va="bottom", **kw)
    ax.text(xb - .25, yb - .08, baslik_yaz("İkisi de arttı"), ha="right", va="top", **kw)
    for i, r in z.iterrows():
        if i == "TR": continue
        ax.scatter(r.dp, r.dr, s=110, fc=KOYU if ters[i] else "white", ec="white" if ters[i] else GRI, lw=1.2 if ters[i] else 1.8, alpha=.9, zorder=4)
    ax.scatter(z.dp["TR"], z.dr["TR"], s=290, fc=TURUNCU, ec="white", lw=2.2, zorder=6)
    yer = {"TR": (0, -24), "RS": (-14, 0), "NL": (0, -16), "PL": (0, 16), "LU": (8, 34 if kart else 30)}
    for i in etiket:
        if i in z.index:
            ax.annotate(AD[i], (z.dp[i], z.dr[i]), xytext=yer.get(i, (0, 15)), textcoords="offset points", ha="right" if i == "RS" else "left" if i == "LU" else "center", va="center",
                        fontsize=f + (2 if i == "TR" else 0), weight="bold", color=TURUNCU if i == "TR" else KOYU, zorder=7)
    ax.set(xlim=(xa, xb), ylim=(ya, yb), xticks=range(-4, int(xb), 4), yticks=[v for v in range(-4, 2) if ya < v < yb])
    ax.set_xticklabels([isaretli(v).replace(",0", "") if v else "0" for v in range(-4, int(xb), 4)], fontsize=f)
    ax.set_yticklabels([isaretli(v).replace(",0", "") if v else "0" for v in range(-4, 2) if ya < v < yb], fontsize=f, color=GRI)
    ax.set_xlabel("Puan Farkındaki Değişim", fontsize=f + .5, labelpad=9)
    ax.text(0, 1.025, "Kattaki Değişim", transform=ax.transAxes, fontsize=f + .5, color=GRI)
    return kaydet(fig, "kart_3_ulkeler" if kart else "4_ulkeler")


# 5. Harita: 2026 kullanım düzeyi
def harita(oran, sinirlar, AD):
    def izdusum(p, b0=15, e0=52):
        b, e = np.radians(np.array(p, float)).T; B, E = np.radians([b0, e0])
        k = np.sqrt(2 / (1 + np.sin(E) * np.sin(e) + np.cos(E) * np.cos(e) * np.cos(b - B)))
        return np.c_[k * np.cos(e) * np.sin(b - B), k * (np.cos(E) * np.sin(e) - np.sin(E) * np.cos(e) * np.cos(b - B))]
    esik = [0, 15, 25, 35, 45, 101]
    fig = cerceve("Kuzey ve batı önde, Türkiye 33 ülke içinde 30. sırada" if len(oran) == 33 and int(oran.rank(ascending=False)["TR"]) == 30 else "Ülkelere göre yapay zeka kullanımı",
                  "10 ve üzeri çalışanı olan şirketlerde yapay zeka kullanım oranı, 2026", "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç. Ülke sınırları: Natural Earth.", boyut=(11, 10.2))
    ax = eksen(fig, bosluk=(0, .1, 0, .1))
    for kod, parca in sinirlar.items():
        v = oran.get(kod, np.nan)
        for p in parca:
            ax.fill(*izdusum(p).T, fc=ACIK if np.isnan(v) else RAMPA[np.digitize(v, esik) - 1], ec=TURUNCU if kod == "TR" else ZEMIN,
                    lw=2.2 if kod == "TR" else .7, zorder=4 if kod == "TR" else 2)
    for kod, xy in {"TR": (35.2, 39), "FI": (26, 63), "DE": (10.3, 51), "FR": (2.4, 46.7), "ES": (-3.7, 40), "PL": (19.3, 52), "IT": (12.2, 43.3), "AT": (14.4, 47.5),
                    "SE": (15, 62), "RO": (25, 45.8), "NO": (9, 61.2), "EL": (21.9, 39.4), "BG": (25.3, 42.6)}.items():
        if kod in oran.index and not np.isnan(oran[kod]):
            x, y = izdusum([xy])[0]; r = np.digitize(oran[kod], esik) - 1
            ax.text(x, y, ("Türkiye\n" if kod == "TR" else "") + "%" + f"{oran[kod]:.0f}", ha="center", va="center", fontsize=13 if kod == "TR" else 10,
                    weight="bold", color=TURUNCU if kod == "TR" else "white" if r >= 3 else KOYU, zorder=6, linespacing=1.25)
    for kod, xy in {"DK": (3.2, 57.2), "NL": (1.6, 54.2)}.items():
        ax.text(*izdusum([xy])[0], f"{AD[kod]}\n%{oran[kod]:.0f}", ha="center", va="center", fontsize=10.5, weight="bold", zorder=6, linespacing=1.25)
    ax.set(xlim=(-.36, .43), ylim=(-.32, .36), aspect="equal", xticks=[], yticks=[])
    ax.legend([Rectangle((0, 0), 1, 1, fc=c) for c in [*RAMPA[::-1], ACIK]], ["%45 ve Üzeri", "%35-45", "%25-35", "%15-25", "%15'in Altı", "Veri Yok"],
              frameon=False, loc="upper left", fontsize=11.5, labelspacing=.55, handlelength=1.4)
    return kaydet(fig, "5_harita")


# 6. Engeller
BOYLAR = [("10-49", "o", "Küçük Şirket (10-49)"), ("50-249", "D", "Orta Ölçekli (50-249)"), ("250+", "s", "Büyük Şirket (250+)")]
def lejant(fig, f, ust=.05, sutun=3):
    x0, _, x1, y1 = fig.alan; h = fig.get_size_inches()[1]
    fig.legend(handles=[Line2D([], [], ls="", marker=m, mfc=GRI, mec=GRI, ms=8 if m == "D" else 9, label=l) for _, m, l in BOYLAR],
               frameon=False, ncols=sutun, loc="upper left", bbox_to_anchor=(x0 - .012, y1 - ust / h), fontsize=f, handletextpad=.2, columnspacing=1.2)


def engeller(e26, dusunen, kart=None):
    """dusunen: düşünüp kullanmayanların payı, küçük, orta ve büyük şirket sırasıyla (Türkiye)."""
    pay = f"küçük {yuzde(dusunen[0])}, orta ölçekli {yuzde(dusunen[1])}, büyük {yuzde(dusunen[2])}"
    fig = cerceve("Küçük şirketlerin ilk engeli uzman,\nbüyük şirketlerin veri gizliliği" if kart else "Türkiye'de küçük şirketlerin ilk engeli uzman, büyük şirketlerin veri gizliliği",
                  "Türkiye'de yapay zekayı değerlendirmiş ancak kullanmayan\nşirketlerin belirttiği nedenler (%), 2026" if kart else "Yapay zekayı değerlendirmiş ancak kullanmayan şirketlerin belirttiği nedenler (%), 2026",
                  f"Kaynak: Eurostat, isoc_e_airnus. Finans sektörü hariç, birden çok yanıt verilebilir.\nBu grubun tüm şirketler içindeki payı{'' if kart else ' (Türkiye)'}: {pay}.", kart, boyut=(13, 7.8))
    f = 12.5 if kart else 11
    sira = (e26[("TR", "10-49")] - e26[("TR", "250+")]).sort_values().index
    for n, (u, ad, c) in enumerate([("TR", "Türkiye", TURUNCU)] if kart else [("TR", "Türkiye", TURUNCU), ("AB", "Avrupa Birliği", PETROL)]):
        ax = eksen(fig, bosluk=(2.75, .2, .0, .95)) if kart else eksen(fig, sol=0 if n == 0 else .62, sag=.6 if n == 0 else 1, bosluk=(2.75 if n == 0 else .1, .2, .0, 1.0))
        for i, k in enumerate(sira):
            v = [e26.loc[k, (u, b)] for b, _, _ in BOYLAR]
            one = k in ("Uzmanlık eksikliği", "Veri koruma ve gizlilik endişesi")
            ax.plot([min(v), max(v)], [i, i], color=CIZGI, lw=6, solid_capstyle="round", zorder=1)
            for j, (x, (_, m, _)) in enumerate(zip(v, BOYLAR)):
                ax.scatter(x, i, s=85 if m == "D" else 120, marker=m, fc=c if one else GRI, ec=ZEMIN, lw=1.5, zorder=4 - j, alpha=1 if one else .8)
                ax.text(92 + j * 17, i, sayi(x), ha="center", va="center", fontsize=f, weight="bold" if x == max(e26[(u, BOYLAR[j][0])]) else "normal",
                        color=c if x == max(e26[(u, BOYLAR[j][0])]) else KOYU)
        for j, t in enumerate(["Küçük", "Orta", "Büyük"]): ax.text(92 + j * 17, len(sira) - .42, t, ha="center", va="bottom", fontsize=f - 1, color=GRI)
        ax.set(xlim=(5, 134), ylim=(-.6, len(sira) - .4), xticks=[], yticks=range(len(sira)))
        ax.set_yticklabels([baslik_yaz(k) for k in sira] if n == 0 else [], fontsize=f)
        for tl, k in zip(ax.get_yticklabels(), sira):
            if k in ("Uzmanlık eksikliği", "Veri koruma ve gizlilik endişesi"): tl.set_weight("bold")
        if not kart: ax.text(0, 1.045, ad, transform=ax.transAxes, fontsize=f + 3, weight="bold", color=c)
    lejant(fig, f)
    return kaydet(fig, "kart_5_engeller" if kart else "6_engeller")


# 7. Farkın azaldığı ülkeler
def azalanlar(gruplar, kodlar, AD):
    """gruplar: küçük, orta ve büyük şirket tabloları."""
    fig = cerceve("Farkın azaldığı ülkelerde küçük şirketler büyük şirketlerden çok puan kazandı", "Şirket büyüklüğüne göre yapay zeka kullanım oranı. İçi boş işaret 2025, dolu işaret 2026.",
                  "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç. Türkiye karşılaştırma amacıyla eklenmiştir, Türkiye'de fark açılmıştır.", boyut=(11, 9.4))
    ax = eksen(fig, bosluk=(1.2, .1, 2.2, .85))
    for i, k in enumerate(kodlar[::-1]):
        c = TURUNCU if k == "TR" else KOYU
        if i % 2 == 0: ax.axhspan(i - .5, i + .5, color=ACIK, alpha=.55, lw=0, zorder=0)
        for j, (v, (_, m, _)) in enumerate(zip(gruplar, BOYLAR)):
            a, b, yy = v.loc[k, "2025"], v.loc[k, "2026"], i + .27 - j * .27
            ax.plot([a, b], [yy, yy], color=HAFIF, lw=3.5, zorder=1, solid_capstyle="round")
            for x, dolu in ((a, False), (b, True)): ax.scatter(x, yy, s=52 if m == "D" else 68, marker=m, fc=c if dolu else ZEMIN, ec=c, lw=1.8, zorder=3)
            ax.text(105 + j * 11, i, isaretli(b - a), ha="center", va="center", fontsize=11.5, weight="bold", color=c)
    ust = len(kodlar) - .42
    ax.text(116, ust + .3, "2025-2026 Değişimi (Puan)", ha="center", fontsize=10.5, color=GRI)
    for j, t in enumerate(["Küçük", "Orta", "Büyük"]): ax.text(105 + j * 11, ust, t, ha="center", fontsize=10.5, color=GRI)
    ax.set(xlim=(0, 98), ylim=(-.5, len(kodlar) - .5), yticks=range(len(kodlar)), xticks=[0, 25, 50, 75])
    ax.xaxis.tick_top(); ax.set_xticklabels(["%0", "%25", "%50", "%75"], fontsize=10.5); ax.grid(axis="x", color=CIZGI, lw=.8); ax.set_axisbelow(True)
    ax.set_yticklabels([AD[k] for k in kodlar[::-1]], fontsize=12)
    lejant(fig, 11, .04)
    return kaydet(fig, "7_farkin_azaldigi_ulkeler")


# 8. Orta ölçekli şirketler: büyük şirketlerle fark hangi yöne gitti?
def orta_olcekli(d, AD, ab, kart=None):
    """d: ülke -> büyük eksi orta ölçekli farkının 2025-2026 değişimi. ab: aynı değer, AB."""
    d = d.sort_values(); sr = int(d.rank(ascending=False)["TR"])
    fig = cerceve("Türkiye'de orta ölçekli şirketlerle\nbüyük şirketlerin farkı da açıldı" if kart else "Türkiye'de orta ölçekli şirketlerle büyük şirketlerin farkı da açıldı",
                  f"Büyük (250+) ve orta ölçekli (50-249) şirketler arasındaki\npuan farkının 2025-2026 değişimi. Türkiye {len(d)} ülke içinde {sr}. sırada.",
                  "Kaynak: Eurostat, isoc_e_aits. Finans sektörü hariç, iki yılda da verisi bulunan ülkeler.\nPuan Farkı = Büyük Şirket Oranı − Orta Ölçekli Şirket Oranı", kart, boyut=(11, 10))
    f = 11 if kart else 10.5
    ax = eksen(fig, bosluk=(.1, .1, .1, .45))
    for i, (k, v) in enumerate(d.items()):
        c = TURUNCU if k == "TR" else KOYU if v > 0 else HAFIF
        ax.barh(i, v, height=.62, color=c, zorder=2)
        ax.text(-.35 if v >= 0 else .35, i, AD[k], ha="right" if v >= 0 else "left", va="center", fontsize=f + (1.5 if k == "TR" else 0), weight="bold" if k == "TR" else "normal", color=TURUNCU if k == "TR" else KOYU)
        ax.text(v + (.3 if v >= 0 else -.3), i, isaretli(v), ha="left" if v >= 0 else "right", va="center", fontsize=f, weight="bold" if k == "TR" else "normal", color=TURUNCU if k == "TR" else GRI)
    ax.axvline(0, color=GRI, lw=1, zorder=3)
    ax.set(xlim=(d.min() - 2.5, d.max() + 2.5), ylim=(-.7, len(d) - .3), xticks=[], yticks=[])
    ax.text(.4, len(d) - .1, "Fark Açıldı", fontsize=f + 1, weight="bold", va="bottom"); ax.text(-.4, len(d) - .1, "Fark Azaldı", fontsize=f + 1, weight="bold", ha="right", color=GRI, va="bottom")
    ax.text(d.max() + 2.3, 1, f"Avrupa Birliği: {isaretli(ab)} puan", ha="right", fontsize=f + 1.5, weight="bold", color=PETROL)
    return kaydet(fig, "kart_4_orta_olcekli" if kart else "8_orta_olcekli")


# 9. Bilişim uzmanı çalıştıran şirketler
def uzmanlar(u):
    fig = cerceve("2022 istisna bir yıl: küçük şirketlerde uzman oranı eski düzeyinde", "Bilişim uzmanı çalıştıran şirketlerin oranı, 2018-2026",
                  "Kaynak: Eurostat, isoc_ske_itspe (2018-2024, finans hariç) ve TÜİK (2026, finans dahil, içi boş işaret). Veri 2021, 2023 ve 2025 için bulunmamaktadır.\nAvrupa Birliği için 2026 verisi henüz kullanılan tabloda yer almamaktadır. Panellerin dikey ölçekleri aynıdır.", boyut=(12.4, 6.6))
    for n, (b, _, ad) in enumerate(BOYLAR):
        ax = eksen(fig, sol=n / 3 + .0, sag=n / 3 + .31, bosluk=(.35, .45, .0, .75))
        for y, c, ys in (("AB", PETROL, "Avrupa Birliği"), ("TR", TURUNCU, "Türkiye")):
            q = u[(u.yer == y) & (u.boy == b)].sort_values("yil")
            ax.plot(q.yil, q.oran, color=c, lw=2.6)
            for r in q.itertuples():
                ax.scatter(r.yil, r.oran, s=62, fc=ZEMIN if r.kaynak == "TUIK" else c, ec=c, lw=1.8, zorder=3)
                if y == "TR" or r.yil in (2018, 2022, 2024):
                    ax.annotate(sayi(r.oran), (r.yil, r.oran), xytext=(0, 12 if y == "AB" else -14), textcoords="offset points", ha="center", va="center", fontsize=9.5, color=c, weight="bold" if y == "TR" else "normal")
            if n == 0: ax.annotate(ys, (2018, q.oran.iloc[0]), xytext=(-6, 28 if y == "AB" else -30), textcoords="offset points", fontsize=11, color=c, weight="bold", va="center")
        ax.set(xlim=(2017.3, 2026.7), ylim=(-4, 90), xticks=[2018, 2020, 2022, 2024, 2026], yticks=[0, 25, 50, 75])
        ax.set_yticklabels(["%0", "%25", "%50", "%75"] if n == 0 else [], fontsize=10, color=GRI); ax.set_xticklabels([2018, 2020, 2022, 2024, 2026], fontsize=10)
        ax.grid(axis="y", color=CIZGI, lw=.8); ax.set_axisbelow(True)
        ax.text(0, 1.04, ad, transform=ax.transAxes, fontsize=12.5, weight="bold")
    return kaydet(fig, "9_bilisim_uzmani")


# 10. Sektörler
def sektorler(t):
    """t: satır sektör adı, sütun TR ve AB (2026 kullanım oranı)."""
    t = t.sort_values("TR")
    fig = cerceve("Her sektörde yapay zeka kullanan şirket var, Türkiye hepsinde geride", "10 ve üzeri çalışanı olan şirketlerde sektöre göre yapay zeka kullanım oranı, 2026",
                  "Kaynak: Eurostat, isoc_e_aitn. Finans sektörü hariç. Sektör verisi şirket büyüklüğüne göre ayrılmamaktadır.", boyut=(11, 7.8))
    ax = eksen(fig, bosluk=(3.1, .1, .4, .65))
    for i, (k, r) in enumerate(t.iterrows()):
        ax.plot([r.TR, r.AB], [i, i], color=CIZGI, lw=6, solid_capstyle="round", zorder=1)
        for v, c, h, dx in ((r.TR, TURUNCU, "right", -1.6), (r.AB, PETROL, "left", 1.6)):
            ax.scatter(v, i, s=130, marker="o" if c == TURUNCU else "s", color=c, ec=ZEMIN, lw=1.5, zorder=3)
            ax.text(v + dx, i, yuzde(v), ha=h, va="center", fontsize=11.5, weight="bold", color=c)
    ax.set(xlim=(0, 80), ylim=(-.6, len(t) - .4), xticks=[], yticks=range(len(t))); ax.set_yticklabels([baslik_yaz(k) for k in t.index], fontsize=11.5)
    x0, _, x1, y1 = fig.alan; h = fig.get_size_inches()[1]
    fig.legend(handles=[Line2D([], [], ls="", marker=m, color=c, ms=9, label=l) for m, c, l in (("o", TURUNCU, "Türkiye"), ("s", PETROL, "Avrupa Birliği"))],
               frameon=False, ncols=2, loc="upper left", bbox_to_anchor=(x0 - .012, y1 - .05 / h), fontsize=12, handletextpad=.2)
    return kaydet(fig, "10_sektorler")


# 11. Büyüyüp orta gruba geçen küçük şirketler farkı ne kadar etkileyebilir?
def gecis(kucuk, buyuk, onceki_fark, gecmis):
    """gecmis: 2005-2011 geçiş hızı (yıllık yaklaşık). Orta gruba geçen şirketler küçük gruba geri eklenir, büyük şirketlerle fark yeniden hesaplanır (varsayımsal)."""
    m = np.linspace(0, 12, 241)
    fark = lambda q: buyuk - (kucuk * 100 + q * m) / (100 + m)
    esik = 100 * (buyuk - onceki_fark - kucuk) / (100 - (buyuk - onceki_fark))      # geçenlerin hepsi kullanıyorsa
    fig = cerceve("Farkın açılmasını yalnız büyüyen küçük şirketlerle açıklamak zor",
                  "Senaryo: bir yılda üst gruba geçen küçük şirketler yine küçük grupta sayılsaydı, büyük şirketlerle fark kaç puan olurdu?",
                  "Kaynak: Eurostat, isoc_e_aits (2026) ve OECD (2014), Tablo 5A verileriyle yapılan varsayımsal hesap. Geçmiş geçiş hızı 2005-2011 dönemine ait\naltı yıllık orandan türetilmiştir, bankalarla kredi ilişkisi olan şirketleri kapsar ve güncel hızı göstermez.", boyut=(12.4, 6.8))
    ax = eksen(fig, bosluk=(.55, .75, 2.6, .35))
    ax.axhline(onceki_fark, color=GRI, lw=1.4, ls=(0, (5, 4))); ax.text(.15, onceki_fark - .35, f"2025 farkı: {sayi(onceki_fark)} puan", fontsize=11.5, color=GRI, va="top")
    for q, c, ad in ((buyuk, KOYU, f"Geçenlerin {yuzde(buyuk)}'ü\nyapay zeka kullanıyorsa\n(büyük şirketler kadar)"), (100, TURUNCU, "Geçenlerin hepsi\nyapay zeka kullanıyorsa\n(en uç durum)")):
        ax.plot(m, fark(q), color=c, lw=3); ax.annotate(ad, (12, fark(q)[-1]), xytext=(12, 0), textcoords="offset points", va="center", fontsize=11.5, color=c, weight="bold", linespacing=1.35)
    ax.axvline(gecmis, color=PETROL, lw=1.6, ls=(0, (2, 3)), zorder=1)
    ax.text(gecmis - .12, 12.4, f"Türkiye, 2005-2011\ngeçiş hızı: yaklaşık {yuzde(gecmis)}", fontsize=11.5, color=PETROL, weight="bold", ha="right", linespacing=1.35)
    for q, c in ((buyuk, KOYU), (100, TURUNCU)):
        v = buyuk - (kucuk * 100 + q * gecmis) / (100 + gecmis)
        ax.scatter(gecmis, v, s=70, fc=ZEMIN, ec=c, lw=2.2, zorder=5); ax.annotate(sayi(v), (gecmis, v), xytext=(8, 11), textcoords="offset points", fontsize=12, weight="bold", color=c)
    ax.scatter(0, buyuk - kucuk, s=110, color=KOYU, zorder=4); ax.annotate(f"2026 farkı: {sayi(buyuk - kucuk)} puan", (0, buyuk - kucuk), xytext=(12, 13), textcoords="offset points", fontsize=11.5, weight="bold")
    ax.scatter(esik, onceki_fark, s=110, color=TURUNCU, zorder=4); ax.annotate(yuzde(esik), (esik, onceki_fark), xytext=(6, 14), textcoords="offset points", fontsize=15, weight="bold", color=TURUNCU)
    ax.set(xlim=(-.15, 12), ylim=(12, 26), xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[15, 20, 25]); ax.set_xticklabels([f"%{v}" for v in range(0, 13, 2)], fontsize=11); ax.set_yticklabels(["15", "20", "25"], fontsize=11, color=GRI)
    ax.set_xlabel("Bir Yılda Üst Gruba Geçen Şirketlerin Kalan Küçük Şirketlere Oranı", fontsize=11.5, labelpad=9); ax.grid(axis="y", color=CIZGI, lw=.8); ax.set_axisbelow(True)
    return kaydet(fig, "11_buyuyen_sirketler")


# 12. Yapay zekalı robot ve otonom araç: büyüklüğe ve sektöre göre
def robotlar(boy, sektor):
    """İki tablo da: satır grup adı, sütun TR ve AB (2026, robot ve otonom araç kullanan şirket oranı)."""
    fig = cerceve("Yapay zekalı robotta Türkiye AB'nin önünde, fark küçük şirketlerde", "Yapay zekalı robot, otonom araç veya drone kullanan şirketlerin oranı, 2026",
                  "Kaynak: Eurostat, isoc_e_aits ve isoc_e_aitn. Finans sektörü hariç, sektörler 10 ve üzeri çalışan. Oran robot sayısını göstermez.\nSu ve atık yönetiminin Türkiye verisi gizli olduğu için bu sektör grafikte yer almamaktadır.", boyut=(12.4, 7.4))
    for t, ad, a, b, sol, sinir in ((boy, "Şirket Büyüklüğüne Göre", 0, .43, 1.75, 14), (sektor.sort_values("TR"), "Sektöre Göre", .47, 1, 2.75, 11)):
        ax = eksen(fig, sol=a, sag=b, bosluk=(sol, .1, .1, .95))
        for i, (_, r) in enumerate(t.iterrows()):
            ax.plot([r.TR, r.AB], [i, i], color=CIZGI, lw=6, solid_capstyle="round", zorder=1)
            for v, d, c, m in ((r.TR, r.AB, TURUNCU, "o"), (r.AB, r.TR, PETROL, "s")):
                esit = r.TR == r.AB
                sag = v > d or (esit and c == TURUNCU)
                y = i + (.07 if c == TURUNCU else -.07) * esit          # eşit oranlarda iki işaret de görünsün
                ax.scatter(v, y, s=120, marker=m, color=c, ec=ZEMIN, lw=1.5, zorder=3)
                ax.annotate(yuzde(v), (v, y), xytext=(10 if sag else -10, 0), textcoords="offset points", ha="left" if sag else "right", va="center", fontsize=11, weight="bold", color=c)
        ax.set(xlim=(-1.6, sinir), ylim=(-.6, len(t) - .4), xticks=[], yticks=range(len(t)))
        ax.set_yticklabels([baslik_yaz(k) for k in t.index], fontsize=11)
        x0, _, x1, y1 = fig.alan; h = fig.get_size_inches()[1]
        fig.text(x0 + (x1 - x0) * a, y1 - .72 / h, ad, fontsize=12.5, weight="bold", va="center")
    fig.legend(handles=[Line2D([], [], ls="", marker=m, color=c, ms=9, label=l) for m, c, l in (("o", TURUNCU, "Türkiye"), ("s", PETROL, "Avrupa Birliği"))],
               frameon=False, ncols=2, loc="upper left", bbox_to_anchor=(x0 - .012, y1 - .02 / h), fontsize=12, handletextpad=.2)
    return kaydet(fig, "12_robotlar")
