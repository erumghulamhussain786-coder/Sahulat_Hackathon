# Sahulat Payments: Data Cleaning and Dashboard

Track: AI & DS (Basic), Data Cleaning
Participant: Erum Ghulam Hussain
Event: Saylani IT FemHack 2026 x Sahulat

## What it does
Cleans the Sahulat file payments_messy.csv, prints before/after counts
for each step, exports a clean CSV, makes 3 charts with insights, and
shows everything in a dark Streamlit dashboard with key findings.

## How to run
1. pip install -r requirements.txt
2. python clean_data.py     (cleans the data, saves output/payments_clean.csv)
3. python charts.py         (makes 3 charts in output/)
4. python test_cases.py     (runs the 4 test cases)
5. streamlit run app.py     (opens the dashboard)

## Cleaning steps
1. Duplicates checked (0 found)
2. Method names unified (jazz cash -> JazzCash, 50 rows)
3. Text amounts converted to numbers (30 rows, e.g. "3510 PKR")
4. Dates validated (0 invalid)
5. Outliers flagged, not deleted (160 rows above PKR 16,757.5)

## Error handling
Missing file, empty file, missing columns and failed save all show a
friendly message instead of crashing.

## Tests
4 test cases (normal, invalid, edge, missing file), all passed.

## Known limitations
- Only payments_messy.csv was cleaned.
- Outliers are flagged but kept, because large payments may be real.

## Links
GitHub: https://github.com/erumghulamhussain786-coder/Sahulat_Hackathon
Live dashboard: (https://sahulat-payments-cleaning-rkmkrhuqemayh3ubagdwce.streamlit.app/)

## AI tools declaration
I used Claude (AI assistant) for guidance and code help.
