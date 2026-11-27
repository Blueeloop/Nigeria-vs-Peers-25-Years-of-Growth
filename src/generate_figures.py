from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "reports" / "figures"

COUNTRY_ORDER = ["Nigeria", "Ghana", "Kenya", "South Africa", "India", "Vietnam"]
COLORS = {
    "Nigeria": "#c62828",
    "Ghana": "#1565c0",
    "Kenya": "#2e7d32",
    "South Africa": "#6a1b9a",
    "India": "#ef6c00",
    "Vietnam": "#00838f",
}


def plot_levels(panel: pd.DataFrame) -> None:
    wide = panel.pivot(index="year", columns="country", values="gdp_per_capita_constant_2015_usd")
    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=140)
    for country in COUNTRY_ORDER:
        ax.plot(wide.index, wide[country], label=country, color=COLORS[country], linewidth=2.4)
    ax.set_title("GDP per capita, 2000–2025", fontsize=16, fontweight="bold")
    ax.set_ylabel("Constant 2015 US$")
    ax.set_xlabel("Year")
    ax.legend(ncol=3, frameon=False)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(FIGURES / "gdp_per_capita_levels.png")
    plt.close(fig)


def plot_index(panel: pd.DataFrame) -> None:
    wide = panel.pivot(index="year", columns="country", values="gdp_per_capita_index_2000")
    nigeria = panel[panel["country"] == "Nigeria"].sort_values("year")
    pre_peak = nigeria[nigeria["year"] <= 2015].nlargest(1, "gdp_per_capita_index_2000").iloc[0]
    recession = nigeria[nigeria["year"] == 2016].iloc[0]
    covid = nigeria[nigeria["year"] == 2020].iloc[0]

    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=140)
    for country in COUNTRY_ORDER:
        linewidth = 3.2 if country == "Nigeria" else 2.0
        ax.plot(wide.index, wide[country], label=country, color=COLORS[country], linewidth=linewidth)
    ax.axhline(100, color="#666666", linewidth=1, linestyle="--", alpha=0.7)
    ax.annotate(
        f"Pre-recession peak\n{int(pre_peak['year'])} · {pre_peak['gdp_per_capita_index_2000']:.0f}",
        xy=(pre_peak["year"], pre_peak["gdp_per_capita_index_2000"]),
        xytext=(2007, 205),
        arrowprops=dict(arrowstyle="->", color="#c62828", linewidth=1.4),
        color="#c62828",
        fontsize=10,
    )
    ax.annotate(
        "2016 recession\n-1.6% growth",
        xy=(recession["year"], recession["gdp_per_capita_index_2000"]),
        xytext=(2016, 132),
        arrowprops=dict(arrowstyle="->", color="#c62828", linewidth=1.4),
        color="#c62828",
        fontsize=10,
    )
    ax.annotate(
        "COVID dip\n-6.4% growth",
        xy=(covid["year"], covid["gdp_per_capita_index_2000"]),
        xytext=(2017, 112),
        arrowprops=dict(arrowstyle="->", color="#c62828", linewidth=1.4),
        color="#c62828",
        fontsize=10,
    )
    ax.set_title("GDP per capita indexed to 2000 = 100", fontsize=16, fontweight="bold")
    ax.set_ylabel("Index (2000 = 100)")
    ax.set_xlabel("Year")
    ax.legend(ncol=3, frameon=False)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(FIGURES / "gdp_per_capita_indexed_2000.png")
    plt.close(fig)


def plot_real_growth(panel: pd.DataFrame) -> None:
    wide = panel.pivot(index="year", columns="country", values="real_growth_annual_pct")
    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=140)
    for country in COUNTRY_ORDER:
        linewidth = 3.2 if country == "Nigeria" else 2.0
        ax.plot(wide.index, wide[country], label=country, color=COLORS[country], linewidth=linewidth)
    ax.axhline(0, color="#666666", linewidth=1, linestyle="--", alpha=0.7)
    ax.annotate(
        "2016 recession",
        xy=(2016, -1.62),
        xytext=(2009, -6.5),
        arrowprops=dict(arrowstyle="->", color="#c62828", linewidth=1.4),
        color="#c62828",
        fontsize=10,
    )
    ax.annotate(
        "COVID dip",
        xy=(2020, -6.37),
        xytext=(2020.5, -2.5),
        arrowprops=dict(arrowstyle="->", color="#c62828", linewidth=1.4),
        color="#c62828",
        fontsize=10,
    )
    ax.set_title("Real GDP growth, 2000–2025", fontsize=16, fontweight="bold")
    ax.set_ylabel("Annual growth (%)")
    ax.set_xlabel("Year")
    ax.legend(ncol=3, frameon=False)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(FIGURES / "real_growth_comparison.png")
    plt.close(fig)


def plot_average_growth(summary: pd.DataFrame) -> None:
    ordered = summary.reindex(COUNTRY_ORDER).sort_values("avg_growth_annual_pct")
    colors = [COLORS[country] for country in ordered.index]
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=140)
    ax.barh(ordered.index, ordered["avg_growth_annual_pct"], color=colors)
    for index, value in enumerate(ordered["avg_growth_annual_pct"]):
        ax.text(value + 0.08, index, f"{value:.1f}%", va="center", fontsize=10)
    ax.set_title("Average annual real GDP growth, 2000–2025", fontsize=15, fontweight="bold")
    ax.set_xlabel("Average growth (%)")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    fig.savefig(FIGURES / "average_growth_by_country.png")
    plt.close(fig)


def build_summary(panel: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for country in COUNTRY_ORDER:
        series = panel[panel["country"] == country].sort_values("year")
        start_value = series["gdp_per_capita_constant_2015_usd"].iloc[0]
        end_value = series["gdp_per_capita_constant_2015_usd"].iloc[-1]
        years = int(series["year"].iloc[-1] - series["year"].iloc[0])
        rows.append(
            {
                "country": country,
                "gdp_per_capita_2000": start_value,
                "gdp_per_capita_2025": end_value,
                "gdp_per_capita_index_2000": end_value / start_value * 100,
                "gdp_per_capita_cagr_pct": ((end_value / start_value) ** (1 / years) - 1) * 100,
                "avg_growth_annual_pct": series["real_growth_annual_pct"].mean(),
            }
        )
    return pd.DataFrame(rows).set_index("country")


def main() -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    panel = pd.read_csv(PROCESSED / "growth_panel.csv")
    summary = build_summary(panel)
    summary.round(4).to_csv(PROCESSED / "summary_stats.csv")

    plot_levels(panel)
    plot_index(panel)
    plot_real_growth(panel)
    plot_average_growth(summary)
    print("Wrote reports/figures/*.png and data/processed/summary_stats.csv")


if __name__ == "__main__":
    main()
