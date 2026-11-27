from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

COUNTRY_NAMES = {
    "NGA": "Nigeria",
    "GHA": "Ghana",
    "KEN": "Kenya",
    "ZAF": "South Africa",
    "IND": "India",
    "VNM": "Vietnam",
}
BASE_YEAR = 2000


def load_indicator(filename: str, column: str) -> pd.DataFrame:
    payload = json.loads((RAW / filename).read_text(encoding="utf-8"))
    rows = []
    for item in payload[1]:
        rows.append(
            {
                "country_code": item["countryiso3code"] or item["country"]["id"],
                "country": item["country"]["value"],
                "year": int(item["date"]),
                column: item["value"],
            }
        )
    return pd.DataFrame(rows)


def main() -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)

    gdp = load_indicator("gdp_per_capita.json", "gdp_per_capita_constant_2015_usd")
    growth = load_indicator("real_growth.json", "real_growth_annual_pct")

    panel = gdp.merge(
        growth,
        on=["country_code", "country", "year"],
        how="outer",
        validate="one_to_one",
    )
    panel["country"] = panel["country_code"].map(COUNTRY_NAMES)
    panel = panel.sort_values(["country_code", "year"]).reset_index(drop=True)

    base = panel[panel["year"] == BASE_YEAR].set_index("country_code")[
        "gdp_per_capita_constant_2015_usd"
    ]
    panel["gdp_per_capita_index_2000"] = (
        panel["gdp_per_capita_constant_2015_usd"] / panel["country_code"].map(base) * 100
    )

    panel.to_csv(PROCESSED / "growth_panel.csv", index=False)
    panel.pivot(
        index="year", columns="country", values="gdp_per_capita_index_2000"
    ).to_csv(PROCESSED / "gdp_per_capita_index_2000.csv")

    expected_rows = len(COUNTRY_NAMES) * (int(panel["year"].max()) - int(panel["year"].min()) + 1)
    missing = panel[
        ["gdp_per_capita_constant_2015_usd", "real_growth_annual_pct", "gdp_per_capita_index_2000"]
    ].isna().sum()
    print(f"Wrote data/processed/growth_panel.csv ({len(panel)} rows; expected {expected_rows})")
    print("Missing values by column:")
    print(missing.to_string())


if __name__ == "__main__":
    main()
