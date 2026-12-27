# AI Use in Enterprises: Türkiye and Europe

Are small and medium-sized firms catching up with large firms in using AI? Do they face the same obstacles? This study compares Türkiye with the European Union and other European countries, using Eurostat and TurkStat (TÜİK) data.

**Nazlı Özgür · December 2026** · [Notebook (in Turkish)](yapay_zeka_kullanimi.ipynb) · [Türkçe](README.md)

## Findings

- The share of firms using AI in Türkiye rose from 7.4% to 13.9% in one year. In the EU it is 32.5%.
- Use rose from 6.6% to 12.7% among small firms and from 23.5% to 36.4% among large firms. The ratio fell from 3.6 to 2.9, while the gap widened from 16.9 to 23.7 percentage points.
- The same pattern holds in 19 of 31 countries: a wider gap and a lower ratio.
- In Türkiye, the gap between medium-sized and large firms widened by 5.6 points. Across the EU it barely changed (−0.2 points).
- Among small firms that considered AI but do not use it, the most common reason is a lack of expertise (74.8%). Among large firms it is data protection and privacy (71.3%).
- 80% of small firms in Türkiye neither use AI nor have considered it.
- Türkiye is ahead of the EU in AI-enabled robots, self-driving vehicles and drones (3.1% against 1.7% of firms). The lead is in small firms: 2.9% against 1.2%.

![AI use by firm size](grafikler/en/3_kucuk_orta_buyuk.png)

![Change in the point gap and the ratio by country](grafikler/en/4_ulkeler.png)

![Change in the gap between medium-sized and large firms](grafikler/en/8_orta_olcekli.png)

All charts are available in English in [`grafikler/en/`](grafikler/en).

## Measures

| Measure | Formula |
|---|---|
| Point Gap | Large Firm Rate − Small Firm Rate |
| Ratio | Large Firm Rate ÷ Small Firm Rate |

Small firms have 10-49 employees, medium-sized firms 50-249, and large firms 250 or more.

## How to Run

```bash
pip install -r requirements.txt
jupyter lab yapay_zeka_kullanimi.ipynb
```

The notebook redraws every chart in Turkish and English.

## Limitations

- The results rest on survey shares and do not show cause and effect.
- Margins of error for these tables could not be found. The ±2 point threshold used in the country count was set for this study.
- Firms with fewer than 10 employees are not covered. The Eurostat tables also exclude the financial sector.

## Sources and License

- Eurostat: [isoc_e_aits](https://ec.europa.eu/eurostat/databrowser/view/isoc_e_aits/default/table?lang=en), [isoc_e_aitn](https://ec.europa.eu/eurostat/databrowser/view/isoc_e_aitn/default/table?lang=en), [isoc_e_airnus](https://ec.europa.eu/eurostat/databrowser/view/isoc_e_airnus/default/table?lang=en), [isoc_ske_itspe](https://ec.europa.eu/eurostat/databrowser/view/isoc_ske_itspe/default/table?lang=en), [sbs_sc_ovw](https://ec.europa.eu/eurostat/databrowser/view/sbs_sc_ovw/default/table?lang=en)
- TurkStat: [Survey on ICT Usage in Enterprises, 2026](https://veriportali.tuik.gov.tr/tr/press/58021)
- Past firm size transitions: [OECD (2014), Table 5A](https://one.oecd.org/document/ECO/WKP%282014%2957/en/pdf)
- Borders: Natural Earth, [world-atlas](https://github.com/topojson/world-atlas) (ISC). Font: [Inter](https://github.com/rsms/inter) (SIL OFL 1.1).
- Code is MIT licensed. Data is subject to the terms of each institution.

The research questions, hypotheses and assessments are Nazlı Özgür's. Code, charts and the literature search were prepared with AI assistance.
