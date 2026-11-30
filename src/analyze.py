from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "economic_indicators.csv"
OUTPUT_DIR = Path("outputs")
VALUE_COLUMNS = [
    "gdp_per_capita_usd",
    "inflation_pct",
    "unemployment_pct",
    "population_m",
]


def main() -> None:
    data = pd.read_csv(DATA_PATH)
    data["year"] = pd.to_numeric(data["year"], errors="coerce")
    for column in VALUE_COLUMNS:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data = data.dropna(subset=["country", "region", "year", *VALUE_COLUMNS])
    data["year"] = data["year"].astype(int)
    data = data.drop_duplicates(["country", "year"], keep="last")
    data = data.sort_values(["country", "year"]).reset_index(drop=True)
    if data.empty:
        raise ValueError("No valid country-year observations remain after cleaning.")

    data["gdp_per_capita_growth_pct"] = (
        data.groupby("country")["gdp_per_capita_usd"].pct_change() * 100
    )

    yearly = (
        data.groupby("year", as_index=False)
        .agg(
            countries=("country", "nunique"),
            mean_gdp_per_capita_usd=("gdp_per_capita_usd", "mean"),
            median_inflation_pct=("inflation_pct", "median"),
            mean_unemployment_pct=("unemployment_pct", "mean"),
        )
        .round(2)
    )

    first = data.groupby("country").first()
    latest = data.groupby("country").last()
    trends = pd.DataFrame(
        {
            "first_year": first["year"],
            "latest_year": latest["year"],
            "first_gdp_per_capita_usd": first["gdp_per_capita_usd"],
            "latest_gdp_per_capita_usd": latest["gdp_per_capita_usd"],
            "mean_inflation_pct": data.groupby("country")["inflation_pct"].mean(),
            "gdp_per_capita_change_pct": (
                latest["gdp_per_capita_usd"] / first["gdp_per_capita_usd"] - 1
            )
            * 100,
        }
    ).reset_index().round(2)

    indicators = data[VALUE_COLUMNS].copy()
    correlation = indicators.corr(method="pearson").round(3)
    inflation_percentiles = np.percentile(data["inflation_pct"], [25, 50, 75])

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    yearly.to_csv(OUTPUT_DIR / "yearly_summary.csv", index=False)
    trends.to_csv(OUTPUT_DIR / "country_trends.csv", index=False)
    correlation.to_csv(OUTPUT_DIR / "indicator_correlations.csv")

    print(f"Valid observations: {len(data)}")
    print(
        "Inflation percentiles (25th, 50th, 75th): "
        + ", ".join(f"{value:.2f}" for value in inflation_percentiles)
    )
    print("Indicator correlations:")
    print(correlation.to_string())
    print(f"Reports written to {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
