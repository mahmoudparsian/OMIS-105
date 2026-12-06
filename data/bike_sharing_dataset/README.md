# Bike Sharing Dataset

Source: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset)

This dataset contains the hourly and daily count of rental bikes in the
Capital Bikeshare system (Washington, D.C.) for 2011 and 2012, with the
weather and season of each hour or day.

| File | Description |
|---|---|
| `day.csv` | One row per day: 731 rows (2011-01-01 to 2012-12-31) |
| `hour.csv` | One row per hour: 17,379 rows (same columns plus `hr`, the hour 0–23) |
| `Readme_original.txt` | The dataset author's original description (2013): every column, its codes, and the license |

Main columns: `dteday` (date), `season` (1 = spring … 4 = winter), `yr` (0 = 2011, 1 = 2012),
`mnth`, `holiday`, `weekday`, `workingday`, `weathersit` (1 = clear … 4 = heavy rain/snow),
`temp`, `atemp`, `hum`, `windspeed` (normalized to 0–1), and the counts `casual`, `registered`, `cnt` (= casual + registered).

Try it in DuckDB (from this folder):

```sql
SELECT yr, SUM(cnt) AS total_rentals
FROM 'day.csv'
GROUP BY yr
ORDER BY yr;
```

## Credit

The dataset was created by Hadi Fanaee-T (University of Porto). Its license asks that publications using it cite:

Fanaee-T, Hadi, and Gama, Joao, "Event labeling combining ensemble detectors and background knowledge",
*Progress in Artificial Intelligence* (2013): pp. 1–15, Springer Berlin Heidelberg,
[doi:10.1007/s13748-013-0040-3](https://doi.org/10.1007/s13748-013-0040-3).

---
*OMIS 105 — Introduction to Database Management Systems — Fall 2026*
