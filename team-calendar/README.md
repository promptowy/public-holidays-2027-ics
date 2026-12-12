# Shared working days across calendars

Combine country calendars into a date-by-date availability matrix. The first and last dates are inclusive. Repeat the date range for each team. Use ISO weekdays, Monday 1 through Sunday 7. Separate days with a vertical bar. Empty closed_dates means no exceptions. Substitute your own holidays, local office closures and days off. Up to 30 teams and 366 days. The example uses fictional office closures. This does not determine statutory holidays.

## Run locally

Requires Python 3.9 or newer. No packages, credentials or network connection needed. From this directory run `python run.py` for the worked example or `python run.py input.csv` with your own UTF-8 data. Save the output in a fresh file with `python run.py input.csv > result.csv` in a UTF-8 shell.

Use exactly the columns in `example.csv`, in the same order. Use comma separators, decimal points and plain identifiers. Limit input to 10,000 rows. Example values are synthetic. Compare the output with `expected.csv` before using your own data.

Project website [https://almanario.com/](https://almanario.com/).
