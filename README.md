# Global Economic Data Analysis

A reproducible Python analysis of synthetic country-year indicators. The project demonstrates data cleaning, panel-style summaries, growth calculations, percentiles, and correlation analysis with pandas and NumPy.

## Indicators

GDP per capita, inflation, unemployment, and population for six country labels over five years. **Every value is synthetic and illustrative**; it is not sourced from national statistical agencies and must not be used as factual economic data.

## Run

Requires Python 3.10+.

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/analyze.py
```

The script writes yearly summaries, country trend summaries, and an indicator correlation matrix under `outputs/`.

## Analysis steps

1. Coerce indicator columns to numeric values and remove invalid rows.
2. Keep one observation per country and year.
3. Calculate within-country GDP-per-capita growth.
4. Summarize yearly means and country-level change.
5. Use NumPy percentiles and Pearson correlation to describe the synthetic sample.

## Structure

- `data/economic_indicators.csv` — small, synthetic teaching dataset
- `src/analyze.py` — cleaning, statistical summaries, and output generation
- `outputs/` — generated files (ignored by Git)

This is a learning exercise, not economic advice or a source for real-world decisions.

## Screenshots and sample output

This is a script-based analysis with no graphical interface. Running it creates yearly summaries, country trend summaries, and an indicator correlation matrix under outputs/.

## Business value

The workflow demonstrates a reproducible way to clean indicator data and compare country-level trends. The included dataset is synthetic and should not be used for real economic decisions.

## Tech stack

Python 3.10+ · pandas · NumPy · CSV.
