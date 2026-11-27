from __future__ import annotations

import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

COUNTRY_CODES = ["NGA", "GHA", "KEN", "ZAF", "IND", "VNM"]
INDICATORS = {
    "gdp_per_capita": "NY.GDP.PCAP.KD",
    "real_growth": "NY.GDP.MKTP.KD.ZG",
}
START_YEAR = 2000
END_YEAR = 2025


def fetch_indicator(indicator_code: str) -> dict:
    countries = ";".join(COUNTRY_CODES)
    url = (
        "https://api.worldbank.org/v2/country/"
        f"{countries}/indicator/{indicator_code}"
        f"?format=json&date={START_YEAR}:{END_YEAR}&per_page=1000"
    )
    with urlopen(url, timeout=30) as response:
        return json.load(response)


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)

    for name, code in INDICATORS.items():
        payload = fetch_indicator(code)
        if payload[0]["pages"] != 1:
            raise RuntimeError(f"Unexpected pagination for {code}: {payload[0]['pages']} pages")
        (RAW / f"{name}.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(f"Wrote data/raw/{name}.json ({payload[0]['total']} observations)")


if __name__ == "__main__":
    main()
