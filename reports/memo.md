# Nigeria vs Peers: 25 Years of Growth

## Executive summary

Nigeria's real GDP per capita increased from **US$1,421.68 in 2000** to **US$2,368.54 in 2025**, an increase of **66.6%** or **2.1% per year**. That performance trails Vietnam, India and Ghana, and is only slightly ahead of Kenya. Nigeria began the period with the second-highest GDP per capita in the group, behind South Africa, but now sits below Vietnam, India and Ghana.

Nigeria's strongest per-capita position came before the 2016 recession, when the indexed series reached **181.9 in 2015**. The recession reduced the index to **174.6 in 2016**, and the COVID-19 shock reduced it further to **156.8 in 2020**. By 2025, the index had recovered only to **166.6**, still below the 2015 peak.

Real GDP growth tells a similar story. Nigeria averaged **4.8%** annual growth from 2000 to 2025, below Vietnam (**6.4%**), India (**6.3%**) and Ghana (**5.6%**), but above Kenya (**4.4%**) and South Africa (**2.2%**). The gap between Nigeria's average real growth and its much slower per-capita growth reflects population growth: total output expanded faster than output per person.

## Data and method

The analysis uses World Bank WDI data pulled directly from the World Bank API:

- `NY.GDP.PCAP.KD`: GDP per capita in constant 2015 US$.
- `NY.GDP.MKTP.KD.ZG`: annual real GDP growth.

The six countries are Nigeria, Ghana, Kenya, South Africa, India and Vietnam. The period is 2000–2025. GDP per capita was indexed to 2000 = 100 for each country, and the two series were merged into a balanced country-year panel with 156 observations and no missing values.

Constant US$ values are used deliberately. Current US$ values would mix real economic changes with exchange-rate and price movements. COVID-era growth rates are interpreted alongside the indexed per-capita series because base effects can make the 2021 rebound look stronger than the underlying recovery in levels.

## Findings

### 1. Nigeria underperformed the fastest-growing peers

Vietnam and India recorded the strongest long-run gains in GDP per capita. Vietnam's index reached **355.4** in 2025 and India's reached **333.5**, compared with Nigeria's **166.6**. Ghana also moved ahead, reaching **221.1**. Kenya ended slightly below Nigeria at **159.6**, while South Africa remained the highest-income country in the group but recorded the weakest long-run growth, with an index of **121.5**.

On a per-capita CAGR basis, Vietnam grew at **5.2%** per year and India at **4.9%**, compared with Nigeria at **2.1%**. This is the central comparison: Nigeria expanded, but much more slowly than the fastest peers.

![GDP per capita indexed to 2000 = 100](reports/figures/gdp_per_capita_indexed_2000.png)

### 2. Nigeria's pre-recession peak was not fully recovered

Nigeria's GDP per capita index peaked at **181.9 in 2015**, before the 2016 recession. The index fell to **174.6 in 2016** and remained below its 2015 level through the rest of the period. By 2025, it was still **15.3 index points** below the 2015 peak.

This matters because the 2025 level is not simply a continuation of the pre-2016 trend. The 2016 recession and the 2020 COVID shock interrupted the earlier path.

![GDP per capita levels](reports/figures/gdp_per_capita_levels.png)

### 3. Recession and pandemic shocks are visible in both series

Nigeria's real GDP growth fell to **-1.6% in 2016**, marking the recession year. The COVID-19 shock was larger: growth fell to **-6.4% in 2020**. The indexed GDP per capita series fell from **171.0 in 2019** to **156.8 in 2020** and then to **155.2 in 2021**, showing that the 2021 rebound of **1.1%** did not restore the lost level.

Annual growth rates around 2020 and 2021 should be read carefully. The 2020 contraction creates a low base, so subsequent growth rates can look stronger than the underlying recovery in levels.

![Real GDP growth comparison](reports/figures/real_growth_comparison.png)

### 4. Nigeria's average growth was mid-pack

Nigeria averaged **4.8%** annual real growth between 2000 and 2025. Vietnam and India averaged above 6%, and Ghana averaged 5.6%. Nigeria was ahead of Kenya at 4.4% and South Africa at 2.2%. This places Nigeria in the middle of the peer group on total-output growth, but lower on per-capita gains.

![Average annual real GDP growth](reports/figures/average_growth_by_country.png)

## Interpretation

The comparison suggests that Nigeria's issue is not the absence of growth, but the pace and durability of growth relative to peers and population. Vietnam and India transformed their per-capita positions over the same period, while Nigeria moved more gradually and suffered interruptions that have not been fully reversed.

The analysis is descriptive. It does not claim that any single policy, commodity price or external event caused the observed differences. The purpose is to document the comparison clearly and avoid overreading short-term growth rebounds.

## Limitations

- The WDI series are revisions-prone and may change as source data are updated.
- Constant US$ GDP per capita supports cross-time comparison but does not capture inequality, purchasing power or household welfare.
- Real GDP growth measures total output, not output per person.
- COVID-era growth rates are affected by base effects.
- Peer comparisons do not control for differences in population size, institutions or economic structure.
