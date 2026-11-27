# Data notes

## Source

[World Bank World Development Indicators (WDI) API](https://api.worldbank.org/v2/country/NGA;GHA;KEN;ZAF;IND;VNM/indicator/NY.GDP.PCAP.KD?format=json&date=2000:2025&per_page=1000).

Indicators:

- `NY.GDP.PCAP.KD` — GDP per capita, constant 2015 US$.
- `NY.GDP.MKTP.KD.ZG` — GDP growth, annual %.

Countries: Nigeria, Ghana, Kenya, South Africa, India and Vietnam.

Period: 2000–2025.

## Raw files

- `data/raw/gdp_per_capita.json`
- `data/raw/real_growth.json`

Both files were pulled directly from the World Bank API by `src/fetch_wdi.py`.

## Processing rules

- The API records were normalized into a country-year panel.
- `src/build_panel.py` merged GDP per capita and real growth into `data/processed/growth_panel.csv`.
- GDP per capita was indexed to 2000 = 100 within each country.
- No values were interpolated or imputed.
- The panel contains 156 rows: six countries across 26 years.
- Missing values were checked across all three analytical columns and none were found.

## Interpretation notes

- Constant 2015 US$ removes price changes over time; current US$ would mix inflation and exchange-rate movements with real output changes.
- GDP per capita is not the same as real GDP growth. Growth measures total output, while per-capita GDP also reflects population changes.
- COVID-19 distorted annual growth rates through a deep 2020 contraction and base effects in 2021. The indexed level series is useful for checking whether the rebound restored lost ground.
- The analysis is descriptive. It compares outcomes across countries but does not establish causes.
