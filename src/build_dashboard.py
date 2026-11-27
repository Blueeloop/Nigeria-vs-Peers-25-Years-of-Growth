from __future__ import annotations

from html import escape
from pathlib import Path
from shutil import copy2
from string import Template

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "reports" / "figures"
DASHBOARD = ROOT / "dashboard"
DOCS = ROOT / "docs"

COUNTRY_ORDER = ["Nigeria", "Ghana", "Kenya", "South Africa", "India", "Vietnam"]

CHARTS = [
    "gdp_per_capita_indexed_2000.png",
    "gdp_per_capita_levels.png",
    "real_growth_comparison.png",
    "average_growth_by_country.png",
]

STYLES = """* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: Segoe UI, Arial, sans-serif;
  color: #dbe7f3;
  background: #0b1725;
}
.dashboard { max-width: 1240px; margin: 0 auto; padding: 28px 24px 40px; }
.hero {
  background: linear-gradient(135deg, #102b43, #0d2135);
  border: 1px solid #1e3a55;
  border-radius: 16px;
  padding: 28px 32px;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 24px;
}
.eyebrow {
  font-size: 11px;
  letter-spacing: .16em;
  text-transform: uppercase;
  color: #9fb4c9;
  font-weight: 700;
}
.hero h1 { margin: 8px 0 7px; font-size: clamp(24px, 3vw, 34px); line-height: 1.15; color: #f4f8fc; }
.hero p { margin: 0; color: #9fb4c9; font-size: 14px; }
.period { text-align: right; min-width: 170px; }
.period span { display: block; font-size: 10px; letter-spacing: .12em; text-transform: uppercase; color: #9fb4c9; }
.period strong { display: block; margin-top: 6px; font-size: 20px; color: #f4f8fc; }
.kpis {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px;
  margin: 20px 0;
}
.kpi, .panel {
  background: #11243a;
  border: 1px solid #213b56;
  border-radius: 14px;
  padding: 18px 20px;
  box-shadow: 0 12px 28px rgba(0, 0, 0, .22);
}
.panel { padding: 22px; }
.kpi .label { font-size: 11px; letter-spacing: .1em; text-transform: uppercase; color: #9fb4c9; font-weight: 800; }
.kpi .value { margin-top: 8px; font-size: 30px; font-weight: 800; color: #f4f8fc; line-height: 1; }
.kpi .meta { display: block; margin-top: 8px; color: #9fb4c9; font-size: 12px; }
.panel h2 { margin: 0; font-size: 18px; color: #f4f8fc; }
.kicker { margin: 5px 0 16px; color: #9fb4c9; font-size: 12px; }
.summary { margin-bottom: 18px; border-left: 4px solid #5aa9e6; }
.summary p { margin: 10px 0 0; font-size: 14px; line-height: 1.65; color: #c6d5e4; }
.main-grid, .chart-grid { display: grid; gap: 18px; }
.main-grid { grid-template-columns: minmax(0, 1.65fr) minmax(320px, 1fr); align-items: stretch; }
.chart-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); margin-top: 18px; }
.chart img {
  display: block;
  width: 100%;
  max-height: 390px;
  object-fit: contain;
  background: #fff;
  border: 1px solid #2b425b;
  border-radius: 10px;
}
.primary .chart img { max-height: 430px; }
table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
th {
  text-align: left;
  font-size: 10px;
  letter-spacing: .08em;
  text-transform: uppercase;
  color: #9fb4c9;
  padding: 0 8px 8px 0;
  border-bottom: 1px solid #2b425b;
}
td { padding: 9px 8px 9px 0; border-bottom: 1px solid #213b56; vertical-align: top; }
.num { text-align: right; white-space: nowrap; }
.strong { font-weight: 800; color: #f4f8fc; }
.ng-row td { color: #ffb4b4; font-weight: 800; }
footer {
  margin-top: 20px;
  padding: 16px 20px;
  display: flex;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
  color: #9fb4c9;
  font-size: 11px;
}
@media (max-width: 980px) {
  .kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .main-grid, .chart-grid { grid-template-columns: 1fr; }
}
@media (max-width: 620px) {
  .dashboard { padding: 16px 12px 28px; }
  .hero { align-items: flex-start; flex-direction: column; padding: 22px; }
  .period { text-align: left; }
  .kpis { grid-template-columns: 1fr; }
  .panel { padding: 18px; }
}
"""


def fmt(value: float, digits: int = 1) -> str:
    return f"{value:,.{digits}f}"


def main() -> None:
    DASHBOARD.mkdir(exist_ok=True)
    DOCS.mkdir(exist_ok=True)
    (DASHBOARD / "dashboard.css").write_text(STYLES, encoding="utf-8")
    (DOCS / "dashboard.css").write_text(STYLES, encoding="utf-8")

    panel = pd.read_csv(PROCESSED / "growth_panel.csv")
    summary = pd.read_csv(PROCESSED / "summary_stats.csv").set_index("country")
    summary = summary.reindex(COUNTRY_ORDER)

    latest_year = int(panel["year"].max())
    nigeria = panel[panel["country"] == "Nigeria"].sort_values("year")
    ng_summary = summary.loc["Nigeria"]
    peak = nigeria[nigeria["year"] <= 2015].nlargest(1, "gdp_per_capita_index_2000").iloc[0]
    covid_growth = float(nigeria[nigeria["year"] == 2020]["real_growth_annual_pct"].iloc[0])
    start_value = float(ng_summary["gdp_per_capita_2000"])
    end_value = float(ng_summary["gdp_per_capita_2025"])

    rows = []
    for country, row in summary.iterrows():
        css_class = " class='ng-row'" if country == "Nigeria" else ""
        rows.append(
            "<tr{css}><td>{country}</td><td class='num'>{index}</td>"
            "<td class='num'>{cagr}%</td><td class='num'>{growth}%</td></tr>".format(
                css=css_class,
                country=escape(country),
                index=fmt(float(row["gdp_per_capita_index_2000"])),
                cagr=fmt(float(row["gdp_per_capita_cagr_pct"]), 2),
                growth=fmt(float(row["avg_growth_annual_pct"]), 2),
            )
        )

    summary_text = (
        f"Nigeria's GDP per capita rose from ${start_value:,.0f} in 2000 to ${end_value:,.0f} "
        f"in {latest_year}, an index of {fmt(float(ng_summary['gdp_per_capita_index_2000']))}. "
        f"That trails Vietnam, India and Ghana. Nigeria's indexed per-capita peak was "
        f"{fmt(float(peak['gdp_per_capita_index_2000']))} in {int(peak['year'])}; by {latest_year} "
        "it had not regained that level."
    )

    for chart in CHARTS:
        copy2(FIGURES / chart, DASHBOARD / chart)
        copy2(FIGURES / chart, DOCS / chart)

    html = Template(
        """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nigeria vs Peers — Growth Dashboard</title>
<link rel="stylesheet" href="dashboard.css">
</head>
<body>
<div class="dashboard">
  <header class="hero">
    <div>
      <div class="eyebrow">Growth monitor</div>
      <h1>Nigeria vs Peers</h1>
      <p>GDP per capita and real growth comparison · Built with Python, HTML and CSS</p>
    </div>
    <div class="period">
      <span>Study period</span>
      <strong>2000 – $latest_year</strong>
    </div>
  </header>

  <section class="kpis">
    <div class="kpi">
      <div class="label">GDP per capita</div>
      <div class="value">$dollar$gdp_value</div>
      <span class="meta">Nigeria · $latest_year · constant 2015 US$dollar</span>
    </div>
    <div class="kpi">
      <div class="label">Indexed since 2000</div>
      <div class="value">$index</div>
      <span class="meta">Nigeria · 2000 = 100</span>
    </div>
    <div class="kpi">
      <div class="label">Average real growth</div>
      <div class="value">$avg_growth%</div>
      <span class="meta">Nigeria · annual average</span>
    </div>
    <div class="kpi">
      <div class="label">COVID-year growth</div>
      <div class="value">$covid%</div>
      <span class="meta">Nigeria · 2020</span>
    </div>
  </section>

  <section class="panel summary">
    <h2>Executive summary</h2>
    <p>$summary</p>
  </section>

  <div class="main-grid">
    <section class="panel primary">
      <h2>Indexed GDP per capita</h2>
      <p class="kicker">Nigeria and peer countries · 2000 = 100</p>
      <div class="chart"><img src="gdp_per_capita_indexed_2000.png" alt="GDP per capita indexed to 2000"></div>
    </section>

    <section class="panel">
      <h2>Country comparison</h2>
      <p class="kicker">Long-run growth and per-capita performance</p>
      <table>
        <thead>
          <tr><th>Country</th><th class="num">Index</th><th class="num">CAGR</th><th class="num">Avg growth</th></tr>
        </thead>
        <tbody>$rows</tbody>
      </table>
    </section>
  </div>

  <div class="chart-grid">
    <section class="panel">
      <h2>GDP per capita levels</h2>
      <p class="kicker">Constant 2015 US$dollar by country</p>
      <div class="chart"><img src="gdp_per_capita_levels.png" alt="GDP per capita levels"></div>
    </section>

    <section class="panel">
      <h2>Real GDP growth</h2>
      <p class="kicker">Annual growth with Nigeria's recession and COVID dip</p>
      <div class="chart"><img src="real_growth_comparison.png" alt="Real GDP growth comparison"></div>
    </section>

    <section class="panel">
      <h2>Average annual growth</h2>
      <p class="kicker">Country ranking across the full period</p>
      <div class="chart"><img src="average_growth_by_country.png" alt="Average growth by country"></div>
    </section>
  </div>

  <footer>
    <span>Source: World Bank World Development Indicators.</span>
    <span>Built with Python, HTML and CSS.</span>
    <span>Method notes are documented in the project README.</span>
  </footer>
</div>
</body>
</html>
"""
    ).substitute(
        dollar="$",
        latest_year=latest_year,
        gdp_value=f"{end_value:,.0f}",
        index=fmt(float(ng_summary["gdp_per_capita_index_2000"])),
        avg_growth=fmt(float(ng_summary["avg_growth_annual_pct"]), 2),
        covid=fmt(covid_growth, 2),
        summary=escape(summary_text),
        rows="".join(rows),
    )

    (DASHBOARD / "index.html").write_text(html, encoding="utf-8")
    (DOCS / "dashboard.html").write_text(html, encoding="utf-8")
    (DOCS / "index.html").write_text(html, encoding="utf-8")
    print("Wrote dashboard/index.html, docs/dashboard.html and docs/index.html")


if __name__ == "__main__":
    main()
