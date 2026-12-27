# Türkiye ve Avrupa'da Şirketlerin Yapay Zeka Kullanımı

Küçük ve orta ölçekli şirketler yapay zeka kullanımında büyük şirketleri yakalıyor mu? Önlerindeki engeller aynı mı? Bu çalışma, Eurostat ve TÜİK verileriyle Türkiye'yi Avrupa Birliği ve diğer Avrupa ülkeleriyle karşılaştırıyor.

**Nazlı Özgür · Aralık 2026** · [Notebook](yapay_zeka_kullanimi.ipynb)

*English summary: AI use nearly doubled among firms in Türkiye between 2025 and 2026 (7.4% to 13.9%). Small firms grew faster than large ones, yet the percentage-point gap between them widened from 16.9 to 23.7. The same pattern holds in 19 of 31 European countries.*

## Bulgular

- Türkiye'de yapay zeka kullanan şirketlerin oranı bir yılda %7,4'ten %13,9'a çıktı. AB'de oran %32,5.
- Küçük şirketlerde kullanım %6,6'dan %12,7'ye, büyük şirketlerde %23,5'ten %36,4'e yükseldi. Kat 3,6'dan 2,9'a indi, puan farkı 16,9'dan 23,7'ye çıktı.
- 31 ülkenin 19'unda aynı tablo var: puan farkı açıldı, kat düştü.
- Türkiye'de orta ölçekli şirketlerle büyük şirketler arasındaki fark 5,6 puan açıldı. AB genelinde neredeyse değişmedi (−0,2 puan).
- Yapay zekayı değerlendirip kullanmayan küçük şirketlerin en sık belirttiği neden uzmanlık eksikliği (%74,8), büyük şirketlerin ise veri koruma ve gizlilik (%71,3).
- Küçük şirketlerin %80'i yapay zekayı ne kullanıyor ne de değerlendirmiş.

![Şirket büyüklüğüne göre yapay zeka kullanımı](grafikler/3_kucuk_orta_buyuk.png)

![Ülkelerde puan farkı ve katın değişimi](grafikler/4_ulkeler.png)

![Orta ölçekli ve büyük şirketler arasındaki farkın değişimi](grafikler/8_orta_olcekli.png)

## Ölçüler

| Ölçü | Formül |
|---|---|
| Puan Farkı | Büyük Şirket Oranı − Küçük Şirket Oranı |
| Kat | Büyük Şirket Oranı ÷ Küçük Şirket Oranı |

Küçük şirket 10-49, orta ölçekli şirket 50-249, büyük şirket 250 ve üzeri çalışanı olan şirkettir.

## Çalıştırma

```bash
pip install -r requirements.txt
jupyter lab yapay_zeka_kullanimi.ipynb
```

Bütün grafikler notebook çalışınca `grafikler/` klasöründe yeniden oluşur.

## Dosyalar

| Dosya | İçerik |
|---|---|
| `yapay_zeka_kullanimi.ipynb` | Veri kontrolleri, analiz, kaynak taraması ve sonuç |
| `gorseller.py` | Grafik fonksiyonları |
| `veri/` | Ham tablolar ve harita sınırları |
| `grafikler/` | Notebook'un ürettiği görseller |

## Sınırlar

- Sonuçlar anket oranlarına dayanıyor, neden-sonuç ilişkisi göstermiyor.
- Bu tablolar için hata payı yayımlanmamış. Ülke sayımında kullanılan ±2 puan eşiği bu çalışma için belirlendi.
- 10'dan az çalışanı olan şirketler ve Eurostat tablolarında finans sektörü kapsam dışı.

## Kaynaklar ve Lisans

- Eurostat: [isoc_e_aits](https://ec.europa.eu/eurostat/databrowser/view/isoc_e_aits/default/table?lang=en), [isoc_e_aitn](https://ec.europa.eu/eurostat/databrowser/view/isoc_e_aitn/default/table?lang=en), [isoc_e_airnus](https://ec.europa.eu/eurostat/databrowser/view/isoc_e_airnus/default/table?lang=en), [isoc_ske_itspe](https://ec.europa.eu/eurostat/databrowser/view/isoc_ske_itspe/default/table?lang=en), [sbs_sc_ovw](https://ec.europa.eu/eurostat/databrowser/view/sbs_sc_ovw/default/table?lang=en)
- TÜİK: Yapay Zeka İstatistikleri ve [Girişimlerde Bilişim Teknolojileri Kullanım Araştırması, 2026](https://veriportali.tuik.gov.tr/tr/press/58021)
- Harita sınırları: Natural Earth, [world-atlas](https://github.com/topojson/world-atlas) (ISC). Yazı tipi: [Inter](https://github.com/rsms/inter) (SIL OFL 1.1).
- Kod MIT lisanslıdır. Veriler kendi kurumlarının kullanım koşullarına tabidir.

Araştırma soruları, hipotezler ve değerlendirmeler Nazlı Özgür'e aittir. Kod, görseller ve kaynak taraması yapay zeka desteğiyle hazırlandı.
