# OMIS 105 <br> Introduction to Database Management Systems

[![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?style=for-the-badge&logo=duckdb&logoColor=black)](https://duckdb.org)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org)
[![Marimo](https://img.shields.io/badge/Marimo-2D2D2D?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iI0YyOEQxQSIgZD0iTTEyIDJDNi40NzcgMiAyIDYuNDc3IDIgMTJzNC40NzcgMTAgMTAgMTAgMTAtNC40NzcgMTAtMTBTMTcuNTIzIDIgMTIgMnoiLz48L3N2Zz4=&logoColor=white)](https://marimo.io)
[![qStudio](https://img.shields.io/badge/qStudio-4A90D9?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHRleHQgeD0iNCIgeT0iMTgiIGZvbnQtc2l6ZT0iMTgiIGZvbnQtd2VpZ2h0PSJib2xkIiBmaWxsPSJ3aGl0ZSI+UTwvdGV4dD48L3N2Zz4=&logoColor=white)](https://www.timestored.com/qstudio/)

**Instructor:** [Dr. Mahmoud Parsian](https://www.scu.edu/business/isa/faculty/parsian/)

📄 **Syllabus:** [SYLLABUS.md](course_information/SYLLABUS.md) · [PDF](course_information/SYLLABUS.pdf) · **Grading:** [ASSIGNMENTS_and_GRADING.md](course_information/ASSIGNMENTS_and_GRADING.md) · **Labs:** [LABS/](LABS/README.md)

# 1. 🏛️ Course Description

* In [this course](https://www.scu.edu/business/isa/academics/courses/), 
you will learn the fundamentals of modern relational data 
management. Topics include SQL, schema design, data modeling, 
querying data with SQL, database applications, and transactions.

* Through lectures, hands-on labs, and assignments, 
you will discover how real-world database systems 
work, the principles behind them, and how they shape 
the way organizations store, retrieve, and analyze 
information every day.

* This course covers the core issues in databases 
  and database management systems (DBMS).
* Students will acquire technical and managerial skills in planning, 
  analysis, design, implementation, and maintenance of databases.
* Hands-on training in relational database design, normalization, 
  SQL, and database implementation is provided.
* Use of a DBMS ([DuckDB](https://duckdb.org)) is required. 
  The course emphasizes the practical issues of managing
  a database environment.

---

# 2. 🧑‍🎓 Target Students

* This course is designed for undergraduate students in the [Department of Information Systems and Analytics](https://www.scu.edu/business/isa/academics/courses/), Santa Clara University.

---

# 3. Course Prerequisite

* [OMIS 30: Introduction to Programming](https://www.scu.edu/business/isa/academics/courses/#collapseOMIS_30)

---

# 4. [Can AI-LLM Write Your SQL?](./why_you_must_learn_SQL/why_you_must_learn_SQL.md)

---

# 5. 🗄️ Folders

| Folder Name                    | Description     |
|------------------------------|-----------------|
|[`README.md`](./README.md)    | The file you are reading/viewing |
|[`course_information`](./course_information) | Course information (labs, grading, policies, and more) |
|[`outline-10-weeks`](./outline-10-weeks) | Outline/TOC for 10 Weeks |
|[`weekly_lectures`](./weekly_lectures) | Weekly Lectures and Notebooks: 10 weeks, plus 3 optional [bonus weeks](./weekly_lectures/bonus) |
|[`weekly_reviews`](./weekly_reviews) | Weekly Reviews and Notebooks: same week folders, plus [bonus weeks](./weekly_reviews/bonus) |
|[`sample_lab`](./sample_lab) | A preview in-class lab (Marimo notebook) — see [`sample_lab/README.md`](./sample_lab/README.md), or [view the solution's rendered output](https://mahmoudparsian.github.io/OMIS-105/sample_lab/sample_lab_solution_output.html) |
|[`books`](./books) | DuckDB and Database Books |
|[`data_stories`](./data_stories) | Data Stories: 36 self-contained Marimo notebooks for deep learning — see [`data_stories/README.md`](./data_stories/README.md) for **which story maps to which week** |
|[`resources`](./resources)| DuckDB Resources, Examples, Sample Databases |
|[`tutorials`](./tutorials) | Database Tutorials and Notebooks |
|[`applications`](./applications) | Sample Streamlit apps built with DuckDB (e.g. the In-N-Out POS + analytics teaching app) |
|[`data`](./data) | Extra practice datasets (CSV): bike sharing, US presidents, 2024 Olympic medals |
|[`software_installation`](./software_installation) | Required software and step-by-step install/verification guides for Python, DuckDB, Marimo, Pandas, Matplotlib, and qStudio |

📦 **No git?** Download any week — its lectures and review together — as one ZIP file. See the [download guide](./course_information/DOWNLOADING_COURSE_FILES.md) for the links and step-by-step help on Mac and Windows.

---

# 6. What is a Database?

##  Database as Collection of Digital Data

A database is an organized collection of digital 
data or information, stored electronically in a 
system. It lets users **store**, **access**, 
**update**, and **manage** information quickly.

![](./images/database_system.png)

## Database as Set of Tables

![](./images/what_is_a_database_2_tables.png)


## How It Works

* Managed by a Database Management System (DBMS) — software that controls access and security.
* Uses query languages like SQL (Structured Query Language) to find and change data.
* Handles multiple users at the same time without losing data.

## Common Types

* **Relational Databases**: Store data in tables with rows and columns. Examples: DuckDB, PostgreSQL, MySQL.
* **NoSQL Databases**: Store flexible or unstructured data, like emails and videos.
* **Cloud Databases**: Built and accessed through virtual cloud platforms. Examples: Snowflake, Amazon RDS, Google Cloud SQL.

---

# 7. Example of a Database

Common database examples include relational systems like DuckDB,
MySQL, and PostgreSQL, and document systems like MongoDB. These
digital storage tools organize information into rows, columns, or
files so computer programs can find and change data fast.

## Relational Databases (SQL)

* **DuckDB**: An in-process, high-performance analytical SQL database. It runs inside your application (no separate server needed) and uses columnar storage with vectorized query execution to make large-scale data analysis fast.
* **MySQL**: Free software used for websites and online stores.
* **PostgreSQL**: A strong, reliable system used in banks and finance apps.
* **Microsoft SQL Server**: A tool that works well with Windows programs.

## Non-Relational Databases (NoSQL)

* **MongoDB**: Saves data in flexible, text-like files instead of strict tables.
* **Redis**: Stores quick key-value pairs for fast memory lookups.
* **Apache Cassandra**: Handles very large amounts of data spread across many servers.

---

# 8. What is a Database Management System?

* A Database Management System (DBMS) is the core software used to **create**, **store**, **manage**, and **retrieve** data in a database.
* It acts as a bridge between a central database and the users or applications that interact with it, keeping data consistent, secure, and easily accessible.

![](https://databasetown.com/wp-content/uploads/2023/03/What-is-DBMS-Components-of-DBMS-Copy-min.jpg)

---

# 9. What is a Relational Database Management System?

* An RDBMS (Relational Database Management System) is software used to store, manage, and retrieve structured data as **tables of rows and columns**.

![](https://media.geeksforgeeks.org/wp-content/uploads/20260124115821542989/rdbms-2.webp)

* Data is organized into **tables of rows and columns**, and these tables are linked using keys to ensure data integrity and let applications query connected information efficiently.

  | `product_id` | `customer_id` | `purchase_date` | `cost` |
  |:------------:|:-------------:|:---------------:|-------:|
  | P0123789     | C00100745     | 2026-02-23      | 123.45 |
  | P0123700     | C00100745     | 2026-02-26      | 45.00  |

* In an RDBMS, "**relational**" means that data is organized into **tables of rows and columns**, and these tables can be logically linked, or related, to one another using shared data values.

---

# 10. Relational Database Tables

Relational database tables are joined using 
shared values between common columns, typically 
a **primary key (PK)** from one table and a 
**foreign key (FK)** in another, to combine 
rows from multiple tables into a single result.

![](./images/relational_database_tables_01.png)

### [Tables and Relationships: `users`, `roles`, and `cities`](./resources/sample_databases/users_roles_cities_tiny/users_roles_cities.md)

| Table name | Table Definition | Primary Key | Foreign Key(s) |
| ---------- | ---------------- | ----------- | -------------- |
| `roles` | `CREATE TABLE roles (` <br> `  id INTEGER PRIMARY KEY,` <br> `  role VARCHAR NOT NULL` <br> `);` | `roles.id` | |
| `cities` | `CREATE TABLE cities (` <br> `  id INTEGER PRIMARY KEY,` <br> `  city VARCHAR NOT NULL` <br> `);` | `cities.id` | |
| `users` | `CREATE TABLE users (` <br> `  id INTEGER PRIMARY KEY,` <br> `  name VARCHAR NOT NULL,` <br> `  role_id INTEGER,` <br> `  city_id INTEGER,` <br><br> `  -- Defining the Foreign Key constraints` <br> `  FOREIGN KEY (role_id) REFERENCES roles(id),` <br> `  FOREIGN KEY (city_id) REFERENCES cities(id)` <br> `);` | `users.id` | `users.role_id -> roles.id` <br> `users.city_id -> cities.id` |

---

# 11. Classic Architecture of DBMS

![](./images/dbms.webp)

---

# 12. Key Concepts of "Relational" Data

* **Tables** (Relations): Data is stored in two-dimensional grids.
* **Row**: Each row represents a single record (for example, a specific customer).
  Each column represents a specific attribute (for example, an email address).
* **Primary Keys**: A unique identifier for every row in a table (like a Customer ID
  or Product ID), so that no two records are exactly identical.
* **Foreign Keys**: A column in one table that points to the Primary Key of another table.
  This creates the "relationship" by linking related records across tables.
* **Normalization**: The process of organizing data into multiple related tables to
  reduce duplication and prevent data errors.

---

# 13. A Table in RDBMS

![](./images/table.webp)

---

# 14. Set of Tables in RDBMS

![](./images/rdbms.webp)

---

![](./images/sql-nosql.webp)

---

# 15. 🦆 DuckDB as RDBMS

* DuckDB is an analytical, in-process SQL database management system.
* DuckDB is lightweight and high-performance, designed for local and embedded data processing.
* **Embedded, serverless architecture**: DuckDB runs directly inside your application process
  (like Python) — no separate server to install or configure. This makes it portable and easy to set up.
* **Fast analytical processing**: Built with a columnar query execution engine, DuckDB is optimized for
  complex SQL queries, aggregations, and instantly querying large files (like Parquet and CSV) directly
  from your local disk or cloud storage.

---

# 16. 📊 Integration of Data Sources

![](./images/duckdb_echo_system.webp)

---

# 17. 🔧 DuckDB Ecosystem

![](./images/duckdb_ecosystem_svg.svg)

---

# 18. 🗓️ Weekly Topics

Ten weeks, two 2-hour sessions each. This table is the authoritative
topic list for the course.

| Week | Topic | Key SQL Concepts |
|------|-------|-----------------|
| 01 | Database Foundations | `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `LIKE`, `DISTINCT` |
| 02 | Relational Modeling | `GROUP BY`, `HAVING`, multi-table schemas |
| 03 | SQL Basics | `CASE`, string functions, `UPPER`, `YEAR`, computed columns |
| 04 | SQL Aggregation | `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `INNER JOIN`, `LEFT JOIN` |
| 05 | SQL Joins | Multi-table `JOIN`, `LEFT JOIN`, `IS NULL`, `COALESCE` |
| 06 | Joins II | `INNER` / `LEFT` / `RIGHT JOIN` practice, finding what is missing, self-joins, 3+ tables |
| 07 | Subqueries | Scalar subqueries, `IN` / `NOT IN` (and the `NULL` trap), `EXISTS`, subqueries in `FROM`, correlated subqueries, CTEs |
| 08 | Database Design | Normalization (1NF, 2NF, 3NF), decomposition |
| 09 | Ranking Functions | `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `PARTITION BY`, filtering a rank with a CTE |
| 10 | Transactions & ACID | `BEGIN`, `COMMIT`, `ROLLBACK`, `CHECK`, `NOT NULL` |
| Bonus | Project Integration *(optional)* | CTEs, subqueries, `EXISTS`, `LAG`, `LEAD`, `NTILE`, `FIRST_VALUE` |
| Bonus | Review & Modern Data *(optional)* | JSON querying, `PIVOT`, `LIST`, `UNNEST`, `CROSS JOIN` |
| Bonus | Query Performance *(optional)* | `EXPLAIN`, `CREATE INDEX`, sargable predicates |

**Changed on October 27, 2026.** Joins are the most important skill in
SQL, and subqueries deserve their own week, so we added **Joins II**
(Week 6) and **Subqueries** (Week 7). Database Design, Query
Performance, and Transactions moved to Weeks 8–10. Project Integration
and Review & Modern Data are now optional bonus weeks, in
[`weekly_lectures/bonus/`](./weekly_lectures/bonus) — nothing was
deleted. If you saved an old ZIP link for Weeks 6–10, use the
[download guide](./course_information/DOWNLOADING_COURSE_FILES.md) for
the new ones.

**Changed on November 5, 2026.** Week 9 now teaches **ranking functions only**
(`ROW_NUMBER`, `RANK`, `DENSE_RANK`). Indexing is a senior-level topic, so the
indexes and query-performance material moved to the optional
[Bonus Week 13](./weekly_lectures/bonus/week13-query-performance). The Week 9
folder and ZIP were renamed to `week09-ranking-functions`.

The [`weekly_lectures/`](./weekly_lectures) slide decks and the
[10-week outline](./outline-10-weeks) describe a somewhat slower pacing.
Where the two disagree, the table above is the one to follow.

Graded work is 20 in-class labs (30 points each), a midterm, and a final
— see [`course_information/ASSIGNMENTS_and_GRADING.md`](./course_information/ASSIGNMENTS_and_GRADING.md)
for the full breakdown.

## Start-Here Tutorials

Small, self-contained notebooks teach the biggest ideas in SQL
analytics. Each has a tiny database you can check by eye, many
charts, and a README.

| Week | Tutorial | What you learn |
|------|----------|----------------|
| 4 | [Learning `GROUP BY`](./weekly_lectures/week04-sql-aggregation/group_by_with_emps_depts) | 18 queries and 11 charts: aggregate functions, `GROUP BY` (basic → advanced), `WHERE` vs. `HAVING`, pivot tables, `GROUP_CONCAT`, and joins with `GROUP BY` |
| 5 | [Your first joins](./weekly_lectures/week05-sql-joins/joins_with_emps_depts) | `INNER`, `LEFT`, `RIGHT`, `FULL OUTER`, and `CROSS` joins, and how to find what is missing |
| 6 | [Joins II](./weekly_lectures/week06-sql-joins-2) | A gym database with gaps on purpose: a join switcher, the `ON` vs. `WHERE` trap, counting with `LEFT JOIN`, self-joins, and an org chart drawn from a query |
| 7 | [Subqueries](./weekly_lectures/week07-subqueries) | A 3-table store: from one-value subqueries to `IN`, `EXISTS`, correlated subqueries, and CTEs — plus why `NOT IN` returns nothing when the list has a `NULL` |

## Career-Readiness Practice

Three optional practice sets prepare you for real data jobs. They use
the Week 5 [students / courses / grades](./weekly_lectures/week05-sql-joins/joins_with_students_and_courses) database (500 students,
50 courses, 8,000 grades). Start after the Week 5 joins notebook.

| Folder | What you practice |
|--------|-------------------|
| [`interview_practice/`](./weekly_lectures/week05-sql-joins/joins_with_students_and_courses/interview_practice) | 12 timed, interview-style SQL questions, from warm-up to hard, with an automatic check under each one |
| [`manager_questions/`](./weekly_lectures/week05-sql-joins/joins_with_students_and_courses/manager_questions) | 8 vague requests from managers ("Has grading gotten easier?"): decide what to measure, write the query, and write the answer you would send |
| [`data_quality/`](./weekly_lectures/week05-sql-joins/joins_with_students_and_courses/data_quality) | Advanced: find duplicates, bad spellings, `NULL`s, and orphan rows in a messy copy of the data, then see which database rules would have stopped each problem |

Each folder has a README, a notebook to try, and an answers notebook.

---

# 19. 🛠️ Working in This Repository

Notes for anyone editing or extending the course materials.

## Notebook Conventions (Marimo + DuckDB)

Every notebook in this repository runs SQL through `con.execute()`
against an in-memory DuckDB connection — **not** through `mo.sql()`:

```python
import duckdb
con = duckdb.connect(database=":memory:")   # this cell returns (con,)
...
con.execute("CREATE OR REPLACE TABLE ...")  # DDL/DML: no .fetchdf()
con.execute("SELECT ...").fetchdf()         # a query cell ends with .fetchdf()
```

- Every cell that touches the database takes `con` as a parameter
  (`def _(con):`). That is what wires the cell into Marimo's reactivity
  graph, since `con.execute()` does not register table names as Python
  variables the way `mo.sql()` did.
- Use `CREATE OR REPLACE TABLE` so a notebook can be re-run.
- Markdown cells: `mo.md("""...""")` with `hide_code=True`.
- No Python comments (`#`) inside SQL — use `--`, so Marimo renders the
  cell as native SQL.
- All of `weekly_lectures/` and `weekly_reviews/` follows this pattern,
  with deliberate exceptions (below). A few older notebooks in
  `data_stories/`, `tutorials/`, and `resources/` still use `mo.sql()`;
  convert one if you happen to edit it.
- **Exception:** the notebooks in
  `weekly_lectures/week04-sql-aggregation/group_by_with_emps_depts/`,
  `weekly_lectures/week05-sql-joins/joins_with_authors_books_orders/`,
  `weekly_lectures/week05-sql-joins/joins_with_emps_depts/`,
  and `weekly_lectures/week05-sql-joins/joins_with_students_and_courses/`
  (including its `interview_practice/`, `manager_questions/`, and
  `data_quality/` subfolders) use native SQL cells on purpose —
  `_df = mo.sql(f"""...""", engine=con)` against a read-only connection
  to a built `.duckdb` file — so students see only the SQL. So does
  `weekly_lectures/week05-sql-joins/joins_for_first_time/`, except
  that its two small tables are built in memory. Do not
  convert them to `con.execute()`.

## Verifying a Notebook

A Marimo notebook is a runnable Python file. Run it **from its own
folder**, so relative `data/` paths resolve, and run it **twice** — the
second run is what catches a missing `CREATE OR REPLACE`:

```bash
cd weekly_lectures/week03-sql-basics
MPLBACKEND=Agg python3 demo1.py && MPLBACKEND=Agg python3 demo1.py
```

Exit code 0 means every cell ran. This is a real check: a notebook
querying a table that does not exist exits 1. Running a notebook does not
rewrite the file, so it is safe to do on a dirty working tree.

## ⚠️ `marimo check --fix` — never point it at a directory

`marimo check --fix` treats **every** `.md` file it finds as a notebook
and rewrites it, injecting YAML frontmatter into plain Markdown and
escaping any `"""` inside. Pointed at a lecture or review folder it will
mangle READMEs, slide decks, labs, quizzes, and notes. `--ignore-scripts`
does not prevent this.

- Safe: `marimo check` (read-only, no `--fix`) — always.
- Safe: `marimo check --fix weekly_reviews/week01-*/*.py` — name the
  `.py` files explicitly.
- Recovery, if it happens: `git checkout -- .`

`.marimo.toml` at the repository root sets `[lint] ignore = ["MF007"]`.
MF007 is `markdown-indentation`: Marimo wants `mo.md()` bodies dedented
to column 0, but this course indents them to match the surrounding
Python. That style is deliberate.

## Writing Style

Course materials are written for senior business students with zero prior
SQL exposure, many of them ESL:

- Short sentences, simple vocabulary.
- Warm, encouraging, professional tone.
- No jargon without an explanation on first use.
- Bullet points for steps and options — prose otherwise.
- Footer on course documents:
  `*OMIS 105 — Introduction to Database Management Systems — Fall 2026*`

---

# 20. 📗 References

[1. SQL Introduction - DuckDB Documentation](https://duckdb.org/docs/current/sql/introduction)

[2. What is a Relational Database - Google](https://cloud.google.com/learn/what-is-a-relational-database)

[3. What is a Relational Database - IBM](https://www.ibm.com/think/topics/relational-databases)

[4. What is a Relational Database - Microsoft](https://azure.microsoft.com/en-us/resources/cloud-computing-dictionary/what-is-a-relational-database)

[5. Introduction to SQL - GitHub](https://github.com/bobbyiliev/introduction-to-sql)

[6. SQL Tutorial - w3schools](https://www.w3schools.com/sql/)

[7. SQL Tutorial - geeksforgeeks](https://www.geeksforgeeks.org/sql/sql-tutorial/)
