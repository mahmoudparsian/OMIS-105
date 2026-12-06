# Data

Extra datasets for practicing SQL on your own. They are not used by the weekly labs:
each week's notebooks and labs keep their own data next to them.

| Dataset | Rows | Description |
|---|---|---|
| [`bike_sharing_dataset/`](bike_sharing_dataset/) | 731 days, 17,379 hours | Bike rentals in Washington, D.C. (2011–2012) with weather and season |
| [`US_Presidents/`](US_Presidents/) | 47 | One row per US president: dates, term, party, vice president |
| `2024_olympic_medalists_all.csv` | 2,202 | Every medal of the Paris 2024 Summer Olympics: medalist, medal, country, event, sport (90 countries, 38 sports) |
| `flights.csv` | 3 | A tiny example file; columns are separated by `\|`, not commas |

Each folder has its own `README.md` with the columns and the source.

## Querying a file with DuckDB

DuckDB reads a CSV file directly; put its path in quotes after `FROM`.
Run these from this `data/` folder:

```sql
-- How many medals did each country win?
SELECT country_medal, COUNT(*) AS medals
FROM '2024_olympic_medalists_all.csv'
GROUP BY country_medal
ORDER BY medals DESC
LIMIT 5;

-- DuckDB finds the | separator by itself
SELECT * FROM 'flights.csv';
```

To keep a file as a table, use `CREATE OR REPLACE TABLE medals AS SELECT * FROM '2024_olympic_medalists_all.csv';`.

---
*OMIS 105 — Introduction to Database Management Systems — Fall 2026*
