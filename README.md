# Nigeria vs Peers: 25 Years of Growth

This project examines how Nigeria's GDP per capita and real GDP growth compared with Ghana, Kenya, South Africa, India and Vietnam between 2000 and 2025. Data were pulled directly from the [World Bank WDI API](https://api.worldbank.org/v2/country/NGA;GHA;KEN;ZAF;IND;VNM/indicator/NY.GDP.PCAP.KD?format=json&date=2000:2025&per_page=1000), then presented as a country-year panel, indexed comparison figures and a one-page visual dashboard.

## Dashboard

The dashboard brings the main comparison into a single view: headline indicators, the indexed GDP per capita series, a country summary table and the supporting growth charts.

[Open the dashboard](dashboard/index.html)

![GDP per capita indexed to 2000 = 100](reports/figures/gdp_per_capita_indexed_2000.png)

## Research question

How has Nigeria's GDP per capita and real growth compared with Ghana, Kenya, South Africa, India and Vietnam since 2000?

## Why this matters

GDP per capita shows how output per person has changed, while real GDP growth shows how the wider economy has expanded. Reading them together separates long-run improvements in average income from shorter-term movements in total output. Comparing Nigeria with four African peers and two high-growth global peers makes the pace of change easier to judge.

## Data and scope

The analysis uses two World Bank WDI indicators:

- `NY.GDP.PCAP.KD`: GDP per capita, constant 2015 US$.
- `NY.GDP.MKTP.KD.ZG`: GDP growth, annual %.

The data cover Nigeria, Ghana, Kenya, South Africa, India and Vietnam from 2000 to 2025. Constant 2015 US$ values are used instead of current US$ values so the comparison reflects real changes over time rather than exchange-rate movement.

## Approach

1. Pulled both indicators directly from the [World Bank WDI API](https://api.worldbank.org/v2/country/NGA;GHA;KEN;ZAF;IND;VNM/indicator/NY.GDP.PCAP.KD?format=json&date=2000:2025&per_page=1000).
2. Normalized the API responses into a clean country-year dataset.
3. Built a balanced panel with 156 observations.
4. Indexed each country's GDP per capita to 2000 = 100.
5. Calculated CAGR, average annual real growth and period endpoints.
6. Reviewed Nigeria's pre-recession peak, the 2016 recession and the 2020 COVID dip alongside indexed levels.

## Headline findings

- Nigeria's GDP per capita rose from **US$1,421.68 in 2000** to **US$2,368.54 in 2025**, an increase of **66.6%**.
- Nigeria's indexed GDP per capita reached **181.9 in 2015**, then fell during the 2016 recession and the 2020 COVID shock.
- By 2025, Nigeria's index was **166.6**, below Vietnam (**355.4**), India (**333.5**) and Ghana (**221.1**).
- Nigeria averaged **4.8%** annual real growth, behind Vietnam, India and Ghana, but ahead of Kenya and South Africa.
- Nigeria's GDP per capita CAGR was **2.1%**, much lower than Vietnam's **5.2%** and India's **4.9%**.
- South Africa remained the highest-income country in the group, but recorded the weakest long-run growth, with its 2025 index at **121.5**.

## Visual highlights

![GDP per capita levels](reports/figures/gdp_per_capita_levels.png)

The level chart shows South Africa remaining above the other countries throughout the period, while Vietnam and India make the strongest gains from lower starting points.

![Real GDP growth comparison](reports/figures/real_growth_comparison.png)

The growth chart highlights Nigeria's 2016 recession and the larger 2020 COVID contraction. Annual growth rates around 2020 and 2021 should be read with care because of base effects.

![Average annual real GDP growth](reports/figures/average_growth_by_country.png)

Nigeria sits in the middle of the peer group on average annual real growth, but lower on long-run GDP per capita gains.

Read the [analytical memo](reports/memo.md) for the full interpretation.

## Tech stack

- **Python:** API extraction, data cleaning, analysis and figure generation.
- **pandas:** panel construction, indexed series and summary statistics.
- **matplotlib:** comparative charts and event annotations.
- **HTML:** semantic structure and content layout for the dashboard.
- **CSS:** responsive layout, visual hierarchy and the dark dashboard theme.

View the [analysis scripts](src/), [dashboard source](dashboard/) and [data notes](notes/data_notes.md).

## Repository structure

```text
Nigeria-vs-Peers-25-Years-of-Growth/
├── README.md
├── requirements.txt
├── .gitattributes
├── .gitignore
├── data/
│   ├── raw/
│   │   ├── gdp_per_capita.json
│   │   └── real_growth.json
│   └── processed/
│       ├── growth_panel.csv
│       ├── gdp_per_capita_index_2000.csv
│       └── summary_stats.csv
├── notebooks/
│   └── growth_analysis.ipynb
├── src/
│   ├── fetch_wdi.py
│   ├── build_panel.py
│   ├── generate_figures.py
│   └── build_dashboard.py
├── dashboard/
│   ├── index.html
│   ├── dashboard.css
│   └── *.png
├── docs/
│   ├── index.html
│   ├── dashboard.html
│   ├── dashboard.css
│   └── *.png
├── reports/
│   ├── memo.md
│   └── figures/
│       ├── gdp_per_capita_indexed_2000.png
│       ├── gdp_per_capita_levels.png
│       ├── real_growth_comparison.png
│       └── average_growth_by_country.png
└── notes/
    └── data_notes.md
```

## Reproducing the analysis

```powershell
py -3 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

py -3 src/fetch_wdi.py
py -3 src/build_panel.py
py -3 src/generate_figures.py
py -3 src/build_dashboard.py
```

## Limitations

- The analysis is descriptive and does not establish causes.
- Constant US$ GDP per capita does not capture inequality, purchasing power or household welfare.
- Real GDP growth measures total output, not output per person.
- COVID-era growth rates are distorted by base effects.
- WDI series are revisions-prone and may change as source data are updated.

## Attribution

Source: World Bank World Development Indicators. Indicator definitions and handling rules are documented in the [data notes](notes/data_notes.md).

## Processed data dictionary

All processed files are in `data/processed/`.

- `data/raw/gdp_per_capita.json` and `data/raw/real_growth.json` are unmodified World Bank WDI API responses refreshed by `src/fetch_wdi.py`.
- `growth_panel.csv` (156 rows: six countries x 26 years): `country_code`, `country`, `year`, `gdp_per_capita_constant_2015_usd`, `real_growth_annual_pct` and `gdp_per_capita_index_2000`.
- `gdp_per_capita_index_2000.csv` (26 rows): one row per year from 2000 to 2025, with one column per country; every country equals 100.0 in 2000.
- `summary_stats.csv` (6 rows): one row per country with `gdp_per_capita_2000`, `gdp_per_capita_2025`, `gdp_per_capita_index_2000`, `gdp_per_capita_cagr_pct` and `avg_growth_annual_pct`.

The summary fields are derived from `growth_panel.csv`; they are not separate WDI series.
