# Course Review — Weeks 1 to 10

📦 **[Download the course review as a ZIP](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/REVIEW_of_10_WEEKS.zip)**: the notebook and its data, in one file. No git needed.

The last class before the final exam (**December 3**) reviews the whole course
in one Marimo notebook.

- [`course_review_weeks_01_to_10.py`](course_review_weeks_01_to_10.py) — one
  database, **ShopSmart** (an online store, 9 tables in `data/`, created **with**
  their keys), one section per week. Every query answers a business question,
  and every number in the text comes from running the query.

## What It Covers

| Week | Topics |
|---|---|
| 1 | tables, rows and columns: `SHOW TABLES`, `DESCRIBE` |
| 2 | primary and foreign keys, 1:N and M:N relationships, keys that reject bad data |
| 3 | `SELECT` with computed columns, `WHERE` (`AND`/`OR` and parentheses, `IN`, `BETWEEN`, `LIKE`), `ORDER BY`, `LIMIT`, `DISTINCT`, `CASE`, string and date functions, `NULL` and `COALESCE`, `ENUM`, CRUD with a sequence |
| 4 | `COUNT(*)` vs. `COUNT(column)` vs. `COUNT(DISTINCT …)`, `GROUP BY`, `WHERE` and `HAVING` together, the logical order of a `SELECT` (and the two errors it explains) |
| 5 | the **3 joins** (`INNER`, `LEFT`, `RIGHT`) side by side on the small employees/departments example, `COUNT` after a `LEFT JOIN`, "rows without a match" |
| 6 | joins over 3 tables, `ON` vs. `WHERE` in a `LEFT JOIN`, self-join |
| 7 | scalar, `IN`, `EXISTS` and correlated subqueries, the `NOT IN` trap on real tables, a derived table, a CTE |
| 8 | 1NF, 2NF, 3NF and the update anomaly |
| 9 | `ROW_NUMBER` / `RANK` / `DENSE_RANK`, "the 2nd highest", ranking vs. `LIMIT`, a **live top N per category**, one row per group |
| 10 | a transaction with `COMMIT` and `ROLLBACK`, ACID |

It ends with **the 10 most common mistakes**, **10 practice questions** (the
answers are hidden; open one only after writing your own query), and a
"Can you …?" checklist for the final exam.

## Run It

```bash
cd weekly_lectures/REVIEW_of_10_WEEKS
marimo edit course_review_weeks_01_to_10.py
```

Needs DuckDB 2.0+, Python 3.11+, and `duckdb pandas marimo matplotlib`.

---

*OMIS 105 — Introduction to Database Management Systems — Fall 2026*
