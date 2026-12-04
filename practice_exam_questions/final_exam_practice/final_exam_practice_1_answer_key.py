import marimo

__generated_with = "0.23.10"
app = marimo.App(width="medium")


@app.cell
def _():
    import duckdb
    import marimo as mo

    return duckdb, mo


@app.cell
def _(duckdb):
    # Build the database in memory. Nothing is read from disk, so
    # this notebook works from any folder. Re-run to reset.
    con = duckdb.connect()
    con.execute(r"""
        CREATE OR REPLACE TABLE trainers (
            trainer_id   INTEGER PRIMARY KEY,
            trainer_name VARCHAR NOT NULL,
            specialty    VARCHAR,
            hire_date    DATE,
            hourly_rate  DECIMAL(6,2),
            manager_id   INTEGER REFERENCES trainers(trainer_id)
        );
        -- managers first: a manager must exist before their team
        INSERT INTO trainers VALUES
            (1, 'Maria Lopez', 'Yoga',     DATE '2019-03-01', 45.00, NULL);
        INSERT INTO trainers VALUES
            (2, 'Kevin Chen',  'Strength', DATE '2020-06-15', 40.00, 1),
            (3, 'Aisha Khan',  'Cycling',  DATE '2021-01-10', 38.00, 1),
            (5, 'Sofia Rossi', 'Yoga',     DATE '2023-02-20', 38.00, 1);
        INSERT INTO trainers VALUES
            (4, 'Tom Baker',   'Strength', DATE '2022-09-01', 35.00, 2),
            (6, 'Liam Park',   'Pilates',  DATE '2024-05-05', 33.00, 3);

        CREATE OR REPLACE TABLE members (
            member_id   INTEGER PRIMARY KEY,
            first_name  VARCHAR NOT NULL,
            last_name   VARCHAR NOT NULL,
            email       VARCHAR,
            city        VARCHAR,
            join_date   DATE,
            plan        VARCHAR CHECK (plan IN ('Basic', 'Plus', 'Premium')),
            referred_by INTEGER
        );
        INSERT INTO members VALUES
            (1,  'Ana',    'Morales', 'anam@scu.edu',         'Santa Clara', DATE '2023-01-15', 'Premium', NULL),
            (2,  'Ben',    'Carter',  'ben.carter@gmail.com', 'San Jose',    DATE '2023-04-02', 'Basic',   1),
            (3,  'Chloe',  'Nguyen',  'chloe.n@yahoo.com',    'Santa Clara', DATE '2024-02-20', 'Plus',    1),
            (4,  'David',  'Kim',     NULL,                   'Sunnyvale',   DATE '2024-07-11', 'Basic',   NULL),
            (5,  'Emma',   'Singh',   'emma.singh@scu.edu',   'San Jose',    DATE '2024-09-30', 'Premium', 3),
            (6,  'Farid',  'Haddad',  'farid.h@gmail.com',    'Campbell',    DATE '2025-01-05', 'Plus',    NULL),
            (7,  'Grace',  'Lee',     'grace.lee@gmail.com',  'Santa Clara', DATE '2025-03-18', 'Premium', 5),
            (8,  'Hugo',   'Martin',  NULL,                   'San Jose',    DATE '2025-06-22', 'Basic',   2),
            (9,  'Isabel', 'Reyes',   'isabel.r@yahoo.com',   'Sunnyvale',   DATE '2025-10-01', 'Plus',    NULL),
            (10, 'Jack',   'Miller',  'jack.m@scu.edu',       'Santa Clara', DATE '2026-01-12', 'Basic',   7),
            (11, 'Kira',   'Patel',   'kira.patel@gmail.com', 'San Jose',    DATE '2026-04-03', 'Premium', NULL),
            (12, 'Leo',    'Wright',  'leo.w@gmail.com',      'Campbell',    DATE '2026-08-19', 'Plus',    3);

        CREATE OR REPLACE TABLE classes (
            class_id   INTEGER PRIMARY KEY,
            class_name VARCHAR NOT NULL,
            category   VARCHAR,
            trainer_id INTEGER REFERENCES trainers(trainer_id),
            capacity   INTEGER,
            price      DECIMAL(6,2)
        );
        INSERT INTO classes VALUES
            (101, 'Sunrise Yoga',     'Yoga',     1,    12, 15.00),
            (102, 'Power Lifting',    'Strength', 2,     8, 20.00),
            (103, 'Spin Express',     'Cycling',  3,    15, 12.00),
            (104, 'Strength Basics',  'Strength', 4,    10, 15.00),
            (105, 'Yin Yoga',         'Yoga',     5,    12, 15.00),
            (106, 'Hill Climb Spin',  'Cycling',  3,    15, 18.00),
            (107, 'Core Pilates',     'Pilates',  NULL, 10, 22.00),
            (108, 'Kettlebell Blast', 'Strength', 2,     8, 20.00),
            (109, 'Evening Flow',     'Yoga',     1,    12, 18.00),
            (110, 'HIIT Circuit',     'HIIT',     4,    10, 25.00);

        CREATE OR REPLACE TABLE bookings (
            booking_id   INTEGER PRIMARY KEY,
            member_id    INTEGER NOT NULL REFERENCES members(member_id),
            class_id     INTEGER NOT NULL REFERENCES classes(class_id),
            booking_date DATE,
            status       VARCHAR CHECK (status IN ('attended', 'no-show', 'cancelled')),
            amount_paid  DECIMAL(6,2)
        );
        INSERT INTO bookings VALUES
            (1001, 1,  101, DATE '2026-01-08', 'attended',  15.00),
            (1002, 2,  102, DATE '2026-01-10', 'attended',  20.00),
            (1003, 3,  101, DATE '2026-01-15', 'attended',  15.00),
            (1004, 1,  103, DATE '2026-01-20', 'no-show',   12.00),
            (1005, 5,  105, DATE '2026-02-03', 'attended',  15.00),
            (1006, 4,  104, DATE '2026-02-07', 'cancelled',  0.00),
            (1007, 7,  109, DATE '2026-02-14', 'attended',  18.00),
            (1008, 3,  106, DATE '2026-02-21', 'attended',  18.00),
            (1009, 2,  108, DATE '2026-03-02', 'attended',  20.00),
            (1010, 6,  103, DATE '2026-03-05', 'attended',  12.00),
            (1011, 1,  109, DATE '2026-03-09', 'attended',  18.00),
            (1012, 8,  104, DATE '2026-03-12', 'no-show',   15.00),
            (1013, 5,  101, DATE '2026-03-18', 'attended',  15.00),
            (1014, 9,  107, DATE '2026-03-25', 'attended',  22.00),
            (1015, 7,  105, DATE '2026-04-02', 'cancelled',  0.00),
            (1016, 10, 102, DATE '2026-04-06', 'attended',  20.00),
            (1017, 10, 102, DATE '2026-04-13', 'attended',  20.00),
            (1018, 3,  109, DATE '2026-04-20', 'attended',  18.00),
            (1019, 6,  106, DATE '2026-05-04', 'no-show',   18.00),
            (1020, 1,  107, DATE '2026-05-11', 'attended',  22.00),
            (1021, 2,  103, DATE '2026-05-19', 'cancelled',  0.00),
            (1022, 9,  105, DATE '2026-06-01', 'attended',  15.00),
            (1023, 4,  108, DATE '2026-06-08', 'attended',  20.00),
            (1024, 5,  109, DATE '2026-06-15', 'attended',  18.00),
            (1025, 7,  101, DATE '2026-07-06', 'attended',  15.00),
            (1026, 8,  102, DATE '2026-07-13', 'attended',  20.00),
            (1027, 3,  103, DATE '2026-08-03', 'no-show',   12.00),
            (1028, 1,  105, DATE '2026-09-07', 'attended',  15.00),
            (1029, 6,  107, DATE '2026-09-14', 'attended',  22.00),
            (1030, 9,  101, DATE '2026-10-05', 'cancelled',  0.00),
            (1031, 5,  106, DATE '2026-10-12', 'attended',  18.00),
            (1032, 10, 104, DATE '2026-11-02', 'attended',  15.00);

        -- Week 8: an old spreadsheet export, one row per booking
        CREATE OR REPLACE TABLE class_signups_flat (
            booking_id INTEGER, member_id INTEGER, member_name VARCHAR,
            member_city VARCHAR, class_id INTEGER, class_name VARCHAR,
            trainer_name VARCHAR, trainer_specialty VARCHAR,
            booking_date DATE, amount_paid DECIMAL(6,2)
        );
        INSERT INTO class_signups_flat VALUES
            (1001, 1, 'Ana Morales', 'Santa Clara', 101, 'Sunrise Yoga', 'Maria Lopez', 'Yoga', DATE '2026-01-08', 15.00),
            (1002, 2, 'Ben Carter', 'San Jose', 102, 'Power Lifting', 'Kevin Chen', 'Strength', DATE '2026-01-10', 20.00),
            (1003, 3, 'Chloe Nguyen', 'Santa Clara', 101, 'Sunrise Yoga', 'Maria Lopez', 'Yoga', DATE '2026-01-15', 15.00),
            (1004, 1, 'Ana Morales', 'Santa Clara', 103, 'Spin Express', 'Aisha Khan', 'Cycling', DATE '2026-01-20', 12.00),
            (1005, 5, 'Emma Singh', 'San Jose', 105, 'Yin Yoga', 'Sofia Rossi', 'Yoga', DATE '2026-02-03', 15.00),
            (1006, 4, 'David Kim', 'Sunnyvale', 104, 'Strength Basics', 'Tom Baker', 'Strength', DATE '2026-02-07', 0.00),
            (1007, 7, 'Grace Lee', 'Santa Clara', 109, 'Evening Flow', 'Maria Lopez', 'Yoga', DATE '2026-02-14', 18.00),
            (1008, 3, 'Chloe Nguyen', 'Santa Clara', 106, 'Hill Climb Spin', 'Aisha Khan', 'Cycling', DATE '2026-02-21', 18.00),
            (1009, 2, 'Ben Carter', 'San Jose', 108, 'Kettlebell Blast', 'Kevin Chen', 'Strength', DATE '2026-03-02', 20.00),
            (1010, 6, 'Farid Haddad', 'Campbell', 103, 'Spin Express', 'Aisha Khan', 'Cycling', DATE '2026-03-05', 12.00),
            (1011, 1, 'Ana Morales', 'Santa Clara', 109, 'Evening Flow', 'Maria Lopez', 'Yoga', DATE '2026-03-09', 18.00),
            (1012, 8, 'Hugo Martin', 'San Jose', 104, 'Strength Basics', 'Tom Baker', 'Strength', DATE '2026-03-12', 15.00),
            (1013, 5, 'Emma Singh', 'San Jose', 101, 'Sunrise Yoga', 'Maria Lopez', 'Yoga', DATE '2026-03-18', 15.00),
            (1014, 9, 'Isabel Reyes', 'Sunnyvale', 107, 'Core Pilates', NULL, NULL, DATE '2026-03-25', 22.00),
            (1015, 7, 'Grace Lee', 'Santa Clara', 105, 'Yin Yoga', 'Sofia Rossi', 'Yoga', DATE '2026-04-02', 0.00),
            (1016, 10, 'Jack Miller', 'Santa Clara', 102, 'Power Lifting', 'Kevin Chen', 'Strength', DATE '2026-04-06', 20.00),
            (1017, 10, 'Jack Miller', 'Santa Clara', 102, 'Power Lifting', 'Kevin Chen', 'Strength', DATE '2026-04-13', 20.00),
            (1018, 3, 'Chloe Nguyen', 'Santa Clara', 109, 'Evening Flow', 'Maria Lopez', 'Yoga', DATE '2026-04-20', 18.00),
            (1019, 6, 'Farid Haddad', 'Campbell', 106, 'Hill Climb Spin', 'Aisha Khan', 'Cycling', DATE '2026-05-04', 18.00),
            (1020, 1, 'Ana Morales', 'Santa Clara', 107, 'Core Pilates', NULL, NULL, DATE '2026-05-11', 22.00),
            (1021, 2, 'Ben Carter', 'San Jose', 103, 'Spin Express', 'Aisha Khan', 'Cycling', DATE '2026-05-19', 0.00),
            (1022, 9, 'Isabel Reyes', 'Sunnyvale', 105, 'Yin Yoga', 'Sofia Rossi', 'Yoga', DATE '2026-06-01', 15.00),
            (1023, 4, 'David Kim', 'Sunnyvale', 108, 'Kettlebell Blast', 'Kevin Chen', 'Strength', DATE '2026-06-08', 20.00),
            (1024, 5, 'Emma Singh', 'San Jose', 109, 'Evening Flow', 'Maria Lopez', 'Yoga', DATE '2026-06-15', 18.00),
            (1025, 7, 'Grace Lee', 'Santa Clara', 101, 'Sunrise Yoga', 'Maria Lopez', 'Hatha Yoga', DATE '2026-07-06', 15.00),
            (1026, 8, 'Hugo Martin', 'San Jose', 102, 'Power Lifting', 'Kevin Chen', 'Strength', DATE '2026-07-13', 20.00),
            (1027, 3, 'Chloe Nguyen', 'Santa Clara', 103, 'Spin Express', 'Aisha Khan', 'Cycling', DATE '2026-08-03', 12.00),
            (1028, 1, 'Ana Morales', 'Santa Clara', 105, 'Yin Yoga', 'Sofia Rossi', 'Yoga', DATE '2026-09-07', 15.00),
            (1029, 6, 'Farid Haddad', 'Campbell', 107, 'Core Pilates', NULL, NULL, DATE '2026-09-14', 22.00),
            (1030, 9, 'Isabel Reyes', 'Sunnyvale', 101, 'Sunrise Yoga', 'Maria Lopez', 'Yoga', DATE '2026-10-05', 0.00),
            (1031, 5, 'Emma Singh', 'San Jose', 106, 'Hill Climb Spin', 'Aisha Khan', 'Cycling', DATE '2026-10-12', 18.00),
            (1032, 10, 'Jack Miller', 'Santa Clara', 104, 'Strength Basics', 'Tom Baker', 'Strength', DATE '2026-11-02', 15.00);
    """)

    # Week 10 tables; reset_wallets() runs this again
    WALLETS_SQL = r"""
        DROP TABLE IF EXISTS w_bookings;
        CREATE OR REPLACE TABLE wallets (
            member_id INTEGER PRIMARY KEY REFERENCES members(member_id),
            balance   DECIMAL(8,2) NOT NULL CHECK (balance >= 0)
        );
        INSERT INTO wallets VALUES
            (1, 50.00), (2, 30.00), (3, 80.00), (4, 0.00), (5, 120.00);
        CREATE TABLE w_bookings (
            booking_id INTEGER PRIMARY KEY,
            member_id  INTEGER NOT NULL,
            class_id   INTEGER NOT NULL REFERENCES classes(class_id),
            amount     DECIMAL(8,2) NOT NULL
        );
    """
    con.execute(WALLETS_SQL)
    return WALLETS_SQL, con


@app.cell(hide_code=True)
def _(WALLETS_SQL, con, mo):
    def run(sql):
        """Run SQL; return the last result, or a red box if it fails."""
        try:
            return con.execute(sql).fetchdf()
        except Exception as err:
            try:
                con.execute("ROLLBACK")  # leave no broken transaction behind
            except Exception:
                pass
            return mo.callout(mo.md(f"**{type(err).__name__}:** {err}"),
                              kind="danger")


    def try_sql(sql):
        """Run one statement in a transaction, then always roll it back."""
        con.execute("BEGIN TRANSACTION")
        try:
            con.execute(sql)
            return "accepted (then rolled back)"
        except Exception as err:
            first = str(err).splitlines()[0].replace("|", "/")
            return f"**rejected**: {type(err).__name__}: {first}"
        finally:
            con.execute("ROLLBACK")


    def reset_wallets():
        """Rebuild the Week 10 tables, so every cell starts the same."""
        con.execute(WALLETS_SQL)
    return reset_wallets, run, try_sql


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # OMIS 105 — Final Exam Practice 1 (Weeks 1–10)

    **Course:** OMIS 105 — Introduction to Database Management Systems
    **Instructor:** Dr. Mahmoud Parsian
    **Database:** Bronco Fitness Club (built in memory by this notebook)

    ---

    This is the **answer key** for `final_exam_practice_1.py`. Under each
    question: a short explanation, then the answer query and its real
    result (DuckDB). Questions marked "trap" also show what goes wrong.

    Each week has **6 questions**: 2 *Simple*, 2 *Intermediate* and
    2 *Intermediate+* (harder: a trap or several steps). 60 questions in total.

    | Week | Topic | Questions |
    |---:|---|---|
    | 1 | Database foundations: `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `LIKE`, `DISTINCT` | Q1–Q6 |
    | 2 | Relational modeling: `GROUP BY`, `HAVING`, keys | Q7–Q12 |
    | 3 | SQL basics: `CASE`, string functions, `YEAR()` | Q13–Q18 |
    | 4 | Aggregation and a first join | Q19–Q24 |
    | 5 | Joins: `LEFT JOIN`, `IS NULL`, `COALESCE` | Q25–Q30 |
    | 6 | Joins II: `RIGHT JOIN`, anti-join, self-join, 3+ tables | Q31–Q36 |
    | 7 | Subqueries: `IN`, `NOT IN`, `EXISTS`, correlated, CTEs | Q37–Q42 |
    | 8 | Database design: 1NF, 2NF, 3NF and anomalies | Q43–Q48 |
    | 9 | Ranking: `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `PARTITION BY` | Q49–Q54 |
    | 10 | Transactions and constraints | Q55–Q60 |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # The Data: Bronco Fitness Club

    | Table | One row per | Notes |
    |---|---|---|
    | `trainers` | trainer | `manager_id` points to another trainer (self-join) |
    | `members` | club member | `email` and `referred_by` can be `NULL` |
    | `classes` | class | `trainer_id` can be `NULL` (no trainer yet) |
    | `bookings` | booking of a class by a member | `status`: `attended`, `no-show`, `cancelled` |
    | `class_signups_flat` | booking (Week 8 only) | an old, **not normalized** spreadsheet export |
    | `wallets`, `w_bookings` | member wallet / paid booking (Week 10 only) | rebuilt by `reset_wallets()` |

    Click a tab to see a table.
    """)
    return


@app.cell
def _(con, mo):
    mo.ui.tabs({
        _t: con.execute(f"SELECT * FROM {_t}").fetchdf()
        for _t in ["trainers", "members", "classes", "bookings",
                   "class_signups_flat", "wallets"]
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 1
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q1 · Week 1 · Simple — Members in one city

    List the `first_name`, `last_name` and `plan` of every member who lives in **San Jose**. Sort by `last_name`.

    **Columns:** `first_name`, `last_name`, `plan`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > A simple `WHERE` filter on text. Text values need single quotes.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT first_name, last_name, plan
        FROM members
        WHERE city = 'San Jose'
        ORDER BY last_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q2 · Week 1 · Simple — Top 3 by price

    Show the **3 most expensive** classes: `class_name` and `price`, most expensive first. If two classes have the same price, show the smaller `class_id` first.

    **Columns:** `class_name`, `price`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `ORDER BY price DESC` puts the highest price first. Two classes cost the same, so the second sort key (`class_id`) decides which one makes the top 3. `LIMIT` always comes last.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT class_name, price
        FROM classes
        ORDER BY price DESC, class_id
        LIMIT 3;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q3 · Week 1 · Intermediate — Pattern matching with LIKE

    List the `first_name` and `email` of members whose email ends with **`@gmail.com`**. Sort by `first_name`.

    **Columns:** `first_name`, `email`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `%` matches any text (also no text). `'%@gmail.com'` means "ends with @gmail.com". Members with a `NULL` email never match.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT first_name, email
        FROM members
        WHERE email LIKE '%@gmail.com'
        ORDER BY first_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q4 · Week 1 · Intermediate — DISTINCT with a date range

    Which **different cities** do members who joined in **2025** live in? Use `BETWEEN`. Show one column, `city`, sorted A to Z.

    **Columns:** `city`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `BETWEEN` includes both ends. `DISTINCT` removes repeated cities, so each city shows once (4 rows).
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT DISTINCT city
        FROM members
        WHERE join_date BETWEEN DATE '2025-01-01' AND DATE '2025-12-31'
        ORDER BY city;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q5 · Week 1 · Intermediate+ — AND / OR and parentheses

    List **Premium** members who live in **Santa Clara or San Jose**: `first_name`, `city`, `plan`. Sort by `first_name`.

    **Columns:** `first_name`, `city`, `plan`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > The parentheses matter. `AND` is evaluated before `OR`, so without them the query means "(Premium **and** Santa Clara) **or** San Jose" and returns 6 rows, including Basic members from San Jose. The correct query returns 4 rows.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT first_name, city, plan
        FROM members
        WHERE plan = 'Premium'
          AND (city = 'Santa Clara' OR city = 'San Jose')
        ORDER BY first_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q6 · Week 1 · Intermediate+ — NOT LIKE and NULL

    List members who **have** an email that is **not** an `scu.edu` address and who joined on or after **2024-07-01**: `first_name`, `email`, `join_date`. Sort by `join_date`.

    **Columns:** `first_name`, `email`, `join_date`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `NOT LIKE` on a `NULL` email gives *unknown*, not *true*, so members with no email are already left out. If the question wanted them too, you would add `OR email IS NULL` in parentheses.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT first_name, email, join_date
        FROM members
        WHERE email NOT LIKE '%@scu.edu'
          AND join_date >= DATE '2024-07-01'
        ORDER BY join_date;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 2
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q7 · Week 2 · Simple — Count per group

    How many members live in each city? Show `city` and `member_count`. Sort by `member_count` (largest first), then `city`.

    **Columns:** `city`, `member_count`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `GROUP BY city` makes one group per city; `COUNT(*)` counts the rows in each group.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT city, COUNT(*) AS member_count
        FROM members
        GROUP BY city
        ORDER BY member_count DESC, city;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q8 · Week 2 · Simple — HAVING

    Which class **categories** have **at least 2** classes? Show `category` and `class_count`, sorted by `category`.

    **Columns:** `category`, `class_count`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `HAVING` filters **groups** after they are counted. `WHERE` cannot use `COUNT(*)`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT category, COUNT(*) AS class_count
        FROM classes
        GROUP BY category
        HAVING COUNT(*) >= 2
        ORDER BY category;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q9 · Week 2 · Intermediate — GROUP BY with a NULL filter

    For each `trainer_id` in `classes`, show the number of classes (`class_count`) and the average price rounded to 2 decimals (`avg_price`). Ignore classes with no trainer. Keep only trainers who teach **2 or more** classes. Sort by `trainer_id`.

    **Columns:** `trainer_id`, `class_count`, `avg_price`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `WHERE` removes rows **before** grouping (the class with no trainer). `HAVING` removes groups **after** grouping.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT trainer_id,
               COUNT(*)              AS class_count,
               ROUND(AVG(price), 2)  AS avg_price
        FROM classes
        WHERE trainer_id IS NOT NULL
        GROUP BY trainer_id
        HAVING COUNT(*) >= 2
        ORDER BY trainer_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q10 · Week 2 · Intermediate — WHERE and HAVING together

    Look only at **attended** bookings. For each `class_id`, show the total `amount_paid` as `total_paid`. Keep classes whose total is **40 or more**. Sort by `total_paid` (largest first), then `class_id`.

    **Columns:** `class_id`, `total_paid`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Row filter (`status`) goes in `WHERE`; group filter (the sum) goes in `HAVING`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT class_id, SUM(amount_paid) AS total_paid
        FROM bookings
        WHERE status = 'attended'
        GROUP BY class_id
        HAVING SUM(amount_paid) >= 40
        ORDER BY total_paid DESC, class_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q11 · Week 2 · Intermediate+ — Primary keys, foreign keys and CHECK

    `booking_id` is the primary key of `bookings`. `member_id` and `class_id` are foreign keys, and `status` must be `attended`, `no-show` or `cancelled`. Which of these `INSERT`s are **rejected**, and why?

    Run one `INSERT` at a time in the cell. `try_sql` always rolls it back, so the data never changes.

    A) `INSERT INTO bookings VALUES (1033, 11, 110, DATE '2026-11-20', 'attended', 25.00);`

    B) `INSERT INTO bookings VALUES (1001, 12, 101, DATE '2026-11-20', 'attended', 15.00);`

    C) `INSERT INTO bookings VALUES (1034, 99, 101, DATE '2026-11-20', 'attended', 15.00);`

    D) `INSERT INTO bookings VALUES (1035, 12, 120, DATE '2026-11-20', 'attended', 15.00);`

    E) `INSERT INTO bookings VALUES (1036, 12, 101, DATE '2026-11-21', 'late', 15.00);`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Only **A** is accepted. **B** repeats booking 1001 (primary key). **C** uses member 99 and **D** uses class 120: neither exists (foreign keys). **E** has a status that the `CHECK` does not allow.
    """)
    return


@app.cell
def _(mo, try_sql):
    _rows = []
    for _label, _sql in [
        ("A", r"""
        INSERT INTO bookings VALUES (1033, 11, 110, DATE '2026-11-20', 'attended', 25.00);
    """),
        ("B", r"""
        INSERT INTO bookings VALUES (1001, 12, 101, DATE '2026-11-20', 'attended', 15.00);
    """),
        ("C", r"""
        INSERT INTO bookings VALUES (1034, 99, 101, DATE '2026-11-20', 'attended', 15.00);
    """),
        ("D", r"""
        INSERT INTO bookings VALUES (1035, 12, 120, DATE '2026-11-20', 'attended', 15.00);
    """),
        ("E", r"""
        INSERT INTO bookings VALUES (1036, 12, 101, DATE '2026-11-21', 'late', 15.00);
    """)
    ]:
        _rows.append(f"| {_label} | {try_sql(_sql)} |")
    mo.md("| Option | Result |\n|---|---|\n" + "\n".join(_rows))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q12 · Week 2 · Intermediate+ — GROUP BY two columns

    Count members for each **city and plan** pair. Show `city`, `plan`, `member_count`; keep only pairs with **2 or more** members. Sort by `city`, then `plan`.

    **Columns:** `city`, `plan`, `member_count`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > With two columns in `GROUP BY`, each group is one (city, plan) combination. Every column in `SELECT` that is not inside an aggregate must be in `GROUP BY`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT city, plan, COUNT(*) AS member_count
        FROM members
        GROUP BY city, plan
        HAVING COUNT(*) >= 2
        ORDER BY city, plan;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 3
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q13 · Week 3 · Simple — CASE price bands

    Show every class with a price band: `class_name`, `price`, `band`. Band = `Budget` if price < 15, `Standard` if price < 20, else `Premium`. Sort by `price`, then `class_name`.

    **Columns:** `class_name`, `price`, `band`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `CASE` checks the `WHEN`s from top to bottom and stops at the first true one, so the second test only needs `price < 20`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT class_name, price,
               CASE
                   WHEN price < 15 THEN 'Budget'
                   WHEN price < 20 THEN 'Standard'
                   ELSE 'Premium'
               END AS band
        FROM classes
        ORDER BY price, class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q14 · Week 3 · Simple — String functions

    For members in **Santa Clara**, show `full_name` (first name, a space, then the last name in CAPITALS) and `name_length` (the number of characters in `first_name || ' ' || last_name`). Sort by `full_name`.

    **Columns:** `full_name`, `name_length`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `||` joins text. `UPPER()` makes capitals. `LENGTH()` counts characters, and the space counts too.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT first_name || ' ' || UPPER(last_name)   AS full_name,
               LENGTH(first_name || ' ' || last_name)  AS name_length
        FROM members
        WHERE city = 'Santa Clara'
        ORDER BY full_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q15 · Week 3 · Intermediate — YEAR() and GROUP BY

    How many members joined in each year? Show `join_year` and `new_members`, sorted by `join_year`.

    **Columns:** `join_year`, `new_members`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `YEAR()` takes the year out of a date. You can group by the same expression.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT YEAR(join_date) AS join_year, COUNT(*) AS new_members
        FROM members
        GROUP BY YEAR(join_date)
        ORDER BY join_year;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q16 · Week 3 · Intermediate — CASE inside an aggregate

    For each `class_id` that has bookings, count the `attended` bookings (`attended`) and the `cancelled` bookings (`cancelled`). Use `SUM(CASE ...)`. Sort by `class_id`.

    **Columns:** `class_id`, `attended`, `cancelled`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Each `CASE` turns a row into 1 or 0, and `SUM` adds them up: a "conditional count". Classes with no bookings do not appear, because they have no rows in `bookings`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT class_id,
               SUM(CASE WHEN status = 'attended'  THEN 1 ELSE 0 END) AS attended,
               SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled
        FROM bookings
        GROUP BY class_id
        ORDER BY class_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q17 · Week 3 · Intermediate+ — Email domains

    Count members per email **domain** (the part after `@`). Show `domain` and `member_count`. Members with no email go in a group called `no email`. Sort by `member_count` (largest first), then `domain`.

    **Columns:** `domain`, `member_count`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `SPLIT_PART(email, '@', 2)` returns the text after `@`. (`SUBSTRING(email, POSITION('@' IN email) + 1)` also works.) For a `NULL` email the result is `NULL`, and `COALESCE` turns it into `'no email'`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT COALESCE(SPLIT_PART(email, '@', 2), 'no email') AS domain,
               COUNT(*) AS member_count
        FROM members
        GROUP BY domain
        ORDER BY member_count DESC, domain;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q18 · Week 3 · Intermediate+ — Computed column + CASE label

    For each member, show `first_name`, `join_date`, `years` (= 2026 minus the join year) and `loyalty`: `Loyal` if years >= 3, `Regular` if years >= 1, else `New`. Sort by `join_date`.

    **Columns:** `first_name`, `join_date`, `years`, `loyalty`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > You cannot use the alias `years` inside the `CASE` of the same `SELECT` in standard SQL, so the expression is repeated. (DuckDB allows the alias, but repeating it works everywhere.)
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT first_name, join_date,
               2026 - YEAR(join_date) AS years,
               CASE
                   WHEN 2026 - YEAR(join_date) >= 3 THEN 'Loyal'
                   WHEN 2026 - YEAR(join_date) >= 1 THEN 'Regular'
                   ELSE 'New'
               END AS loyalty
        FROM members
        ORDER BY join_date;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 4
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q19 · Week 4 · Simple — COUNT(*) vs COUNT(column)

    Show three numbers from `members`: `total_members`, `members_with_email` and `members_without_email`.

    **Columns:** `total_members`, `members_with_email`, `members_without_email`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `COUNT(*)` counts rows (12). `COUNT(email)` skips `NULL`s (10). The difference is the members with no email (2).
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT COUNT(*)                AS total_members,
               COUNT(email)            AS members_with_email,
               COUNT(*) - COUNT(email) AS members_without_email
        FROM members;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q20 · Week 4 · Simple — MIN, MAX, AVG

    Show the cheapest (`min_price`), most expensive (`max_price`) and average (`avg_price`, rounded to 2 decimals) class price.

    **Columns:** `min_price`, `max_price`, `avg_price`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Without `GROUP BY`, an aggregate turns the whole table into one row. The average is 18.00.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT MIN(price)            AS min_price,
               MAX(price)            AS max_price,
               ROUND(AVG(price), 2)  AS avg_price
        FROM classes;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q21 · Week 4 · Intermediate — Aggregate per status

    For each booking `status`, show the number of bookings (`bookings`) and the total `amount_paid` (`total_paid`). Sort by `bookings` (largest first).

    **Columns:** `status`, `bookings`, `total_paid`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > One row per status. Cancelled bookings paid 0, so their total is 0.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT status,
               COUNT(*)         AS bookings,
               SUM(amount_paid) AS total_paid
        FROM bookings
        GROUP BY status
        ORDER BY bookings DESC;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q22 · Week 4 · Intermediate — First join: revenue per class

    Join `bookings` and `classes` to show the revenue per class: `class_name` and `revenue` (sum of `amount_paid`). Sort by `revenue` (largest first), then `class_name`.

    **Columns:** `class_name`, `revenue`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > The join brings the class name next to each booking. Then `GROUP BY` adds up per class. A class with no bookings is not in the result (inner join), so there are 9 rows.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT c.class_name, SUM(b.amount_paid) AS revenue
        FROM bookings b
        JOIN classes c ON c.class_id = b.class_id
        GROUP BY c.class_name
        ORDER BY revenue DESC, c.class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q23 · Week 4 · Intermediate+ — HAVING on an average

    For each `category`, show `class_count` and `avg_price` (rounded to 2 decimals). Keep only categories whose average price is **above 16**. Sort by `avg_price` (largest first).

    **Columns:** `category`, `class_count`, `avg_price`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `HAVING` uses the real average, not the rounded alias. Yoga's average is exactly 16, so it is **not** above 16.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT category,
               COUNT(*)             AS class_count,
               ROUND(AVG(price), 2) AS avg_price
        FROM classes
        GROUP BY category
        HAVING AVG(price) > 16
        ORDER BY avg_price DESC;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q24 · Week 4 · Intermediate+ — COUNT(DISTINCT ...)

    Find classes where some member booked **more than once**: show `class_name`, `bookings` (all bookings) and `members` (different members). Keep only classes where `bookings` > `members`.

    **Columns:** `class_name`, `bookings`, `members`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `COUNT(DISTINCT member_id)` counts each member once. When it is smaller than `COUNT(*)`, someone booked that class twice.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT c.class_name,
               COUNT(*)                    AS bookings,
               COUNT(DISTINCT b.member_id) AS members
        FROM bookings b
        JOIN classes c ON c.class_id = b.class_id
        GROUP BY c.class_name
        HAVING COUNT(*) > COUNT(DISTINCT b.member_id)
        ORDER BY c.class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 5
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q25 · Week 5 · Simple — LEFT JOIN keeps everyone

    Show **every** member with their number of bookings: `member_id`, `first_name`, `bookings`. Members with no bookings must show 0. Sort by `bookings` (largest first), then `member_id`.

    **Columns:** `member_id`, `first_name`, `bookings`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Count a column from the right table (`b.booking_id`), not `COUNT(*)`. For a member with no bookings that column is `NULL`, so the count is 0. `COUNT(*)` would wrongly give 1.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT m.member_id, m.first_name, COUNT(b.booking_id) AS bookings
        FROM members m
        LEFT JOIN bookings b ON b.member_id = m.member_id
        GROUP BY m.member_id, m.first_name
        ORDER BY bookings DESC, m.member_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q26 · Week 5 · Simple — Find the missing: LEFT JOIN + IS NULL

    Which members have **never** made a booking? Show `member_id`, `first_name`, `last_name`, sorted by `member_id`.

    **Columns:** `member_id`, `first_name`, `last_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > After a `LEFT JOIN`, a member with no match has `NULL` in every `bookings` column. `IS NULL` keeps exactly those rows. (`= NULL` never works.)
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT m.member_id, m.first_name, m.last_name
        FROM members m
        LEFT JOIN bookings b ON b.member_id = m.member_id
        WHERE b.booking_id IS NULL
        ORDER BY m.member_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q27 · Week 5 · Intermediate — COALESCE for a missing trainer

    List every class with its trainer: `class_name`, `trainer_name`. If a class has no trainer, show `TBD`. Sort by `class_name`.

    **Columns:** `class_name`, `trainer_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > The `LEFT JOIN` keeps the class with no trainer; `COALESCE` replaces its `NULL` name with `'TBD'`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT c.class_name, COALESCE(t.trainer_name, 'TBD') AS trainer_name
        FROM classes c
        LEFT JOIN trainers t ON t.trainer_id = c.trainer_id
        ORDER BY c.class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q28 · Week 5 · Intermediate — Classes nobody booked

    Which classes have **no bookings at all**? Show `class_id` and `class_name`.

    **Columns:** `class_id`, `class_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Same pattern as before, with `classes` on the left.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT c.class_id, c.class_name
        FROM classes c
        LEFT JOIN bookings b ON b.class_id = c.class_id
        WHERE b.booking_id IS NULL
        ORDER BY c.class_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q29 · Week 5 · Intermediate+ — Totals that show 0, not NULL

    For **every** class, show `class_name`, `bookings` (count) and `revenue` (sum of `amount_paid`). A class with no bookings must show 0 for **both**. Sort by `revenue` (largest first), then `class_name`.

    **Columns:** `class_name`, `bookings`, `revenue`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `COUNT` of nothing is 0, but `SUM` of nothing is `NULL`. That is why `SUM` needs `COALESCE(..., 0)`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT c.class_name,
               COUNT(b.booking_id)              AS bookings,
               COALESCE(SUM(b.amount_paid), 0)  AS revenue
        FROM classes c
        LEFT JOIN bookings b ON b.class_id = c.class_id
        GROUP BY c.class_name
        ORDER BY revenue DESC, c.class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q30 · Week 5 · Intermediate+ — Filter in ON, not in WHERE

    Show **every** member with their number of **attended** bookings: `first_name`, `attended`. Members with no attended booking must show 0. Sort by `attended` (largest first), then `first_name`.

    **Columns:** `first_name`, `attended`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > The condition on the right table goes in `ON`. If you put `b.status = 'attended'` in `WHERE`, it removes the `NULL` rows of members with no bookings, so the `LEFT JOIN` acts like an inner join: 10 rows instead of 12.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT m.first_name, COUNT(b.booking_id) AS attended
        FROM members m
        LEFT JOIN bookings b
               ON b.member_id = m.member_id
              AND b.status = 'attended'
        GROUP BY m.member_id, m.first_name
        ORDER BY attended DESC, m.first_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 6
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q31 · Week 6 · Simple — INNER JOIN

    List classes **that have a trainer**, with the trainer's name: `class_name`, `trainer_name`. Sort by `class_name`.

    **Columns:** `class_name`, `trainer_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > An inner join keeps only matching rows: the class with no trainer and the trainer with no class both drop out (9 rows).
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT c.class_name, t.trainer_name
        FROM classes c
        INNER JOIN trainers t ON t.trainer_id = c.trainer_id
        ORDER BY c.class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q32 · Week 6 · Simple — RIGHT JOIN

    Use a **RIGHT JOIN** from `classes` to `trainers` to list **every trainer** and the classes they teach: `trainer_name`, `class_name`. Sort by `trainer_name`, then `class_name`.

    **Columns:** `trainer_name`, `class_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `RIGHT JOIN` keeps every row of the **right** table (`trainers`). A trainer with no class shows `NULL` as `class_name`. It is the same as `trainers LEFT JOIN classes`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT t.trainer_name, c.class_name
        FROM classes c
        RIGHT JOIN trainers t ON t.trainer_id = c.trainer_id
        ORDER BY t.trainer_name, c.class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q33 · Week 6 · Intermediate — Anti-join

    Which trainers teach **no class**? Show `trainer_name` and `specialty`.

    **Columns:** `trainer_name`, `specialty`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > An anti-join finds rows with **no** partner. `NOT EXISTS` (Week 7) gives the same answer.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT t.trainer_name, t.specialty
        FROM trainers t
        LEFT JOIN classes c ON c.trainer_id = t.trainer_id
        WHERE c.class_id IS NULL
        ORDER BY t.trainer_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q34 · Week 6 · Intermediate — Self-join

    Show each trainer with their manager: `trainer_name`, `manager_name`. The head trainer has no manager: show `none`. Sort by `trainer_name`.

    **Columns:** `trainer_name`, `manager_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > A self-join uses the same table twice with two aliases (`t` = trainer, `m` = manager). `LEFT JOIN` keeps the head trainer.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT t.trainer_name,
               COALESCE(m.trainer_name, 'none') AS manager_name
        FROM trainers t
        LEFT JOIN trainers m ON m.trainer_id = t.manager_id
        ORDER BY t.trainer_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q35 · Week 6 · Intermediate+ — Three tables, one optional

    For **attended** bookings in **March 2026**, show `booking_date`, `member_name` (first + space + last), `class_name` and `trainer_name` (`TBD` if the class has no trainer). Sort by `booking_date`.

    **Columns:** `booking_date`, `member_name`, `class_name`, `trainer_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > One March booking is for a class with no trainer. An inner join to `trainers` silently drops it (4 rows instead of 5). Only the last join must be a `LEFT JOIN`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT b.booking_date,
               m.first_name || ' ' || m.last_name AS member_name,
               c.class_name,
               COALESCE(t.trainer_name, 'TBD')    AS trainer_name
        FROM bookings b
        JOIN members m       ON m.member_id = b.member_id
        JOIN classes c       ON c.class_id = b.class_id
        LEFT JOIN trainers t ON t.trainer_id = c.trainer_id
        WHERE b.status = 'attended'
          AND b.booking_date BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
        ORDER BY b.booking_date;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q36 · Week 6 · Intermediate+ — Four tables with zeros

    For **every** trainer, count the **different members** who **attended** one of their classes: `trainer_name`, `members_taught`. Trainers with none show 0. Sort by `members_taught` (largest first), then `trainer_name`.

    **Columns:** `trainer_name`, `members_taught`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Start from `trainers` so every trainer stays, use `LEFT JOIN` all the way, and put the status filter in `ON`. `COUNT(DISTINCT ...)` counts a member only once per trainer.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT t.trainer_name,
               COUNT(DISTINCT b.member_id) AS members_taught
        FROM trainers t
        LEFT JOIN classes c  ON c.trainer_id = t.trainer_id
        LEFT JOIN bookings b ON b.class_id = c.class_id
                            AND b.status = 'attended'
        GROUP BY t.trainer_name
        ORDER BY members_taught DESC, t.trainer_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 7
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q37 · Week 7 · Simple — Scalar subquery

    List classes that cost **more than the average** class price: `class_name`, `price`. Sort by `price` (largest first), then `class_name`.

    **Columns:** `class_name`, `price`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > The subquery returns one value (the average), so it can be used like a number in `WHERE`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT class_name, price
        FROM classes
        WHERE price > (SELECT AVG(price) FROM classes)
        ORDER BY price DESC, class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q38 · Week 7 · Simple — IN with a subquery

    Using `IN` (no join), list members who booked **at least one Yoga** class: `first_name`, `last_name`. Sort by `first_name`.

    **Columns:** `first_name`, `last_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Read it from the inside out: Yoga class ids → bookings of those classes → the members. `IN` never repeats a member.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT first_name, last_name
        FROM members
        WHERE member_id IN (
            SELECT member_id
            FROM bookings
            WHERE class_id IN (SELECT class_id FROM classes WHERE category = 'Yoga')
        )
        ORDER BY first_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q39 · Week 7 · Intermediate — The NOT IN trap

    Which members have **never referred** anyone (their `member_id` never appears in `referred_by`)? Show `member_id` and `first_name`, sorted by `member_id`. Careful: `referred_by` contains `NULL`s.

    **Columns:** `member_id`, `first_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Without `WHERE referred_by IS NOT NULL` the query returns **0 rows**. `x NOT IN (..., NULL)` is never true, because SQL cannot be sure `x` is different from an unknown value. With the filter: 7 rows. `NOT EXISTS` does not have this problem.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT member_id, first_name
        FROM members
        WHERE member_id NOT IN (
            SELECT referred_by
            FROM members
            WHERE referred_by IS NOT NULL
        )
        ORDER BY member_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q40 · Week 7 · Intermediate — EXISTS

    Using `EXISTS`, list classes that have **at least one no-show**: `class_id`, `class_name`. Sort by `class_id`.

    **Columns:** `class_id`, `class_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `EXISTS` is true as soon as the subquery finds one row. The subquery refers to the outer row (`c.class_id`).
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT c.class_id, c.class_name
        FROM classes c
        WHERE EXISTS (
            SELECT 1
            FROM bookings b
            WHERE b.class_id = c.class_id
              AND b.status = 'no-show'
        )
        ORDER BY c.class_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q41 · Week 7 · Intermediate+ — Correlated subquery

    For each city, find the member(s) who joined **first** in that city: `city`, `first_name`, `join_date`. Use a correlated subquery. Sort by `city`.

    **Columns:** `city`, `first_name`, `join_date`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > The subquery runs once per outer row and uses that row's city (`m2.city = m.city`). It returns the earliest date in **that** city.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT m.city, m.first_name, m.join_date
        FROM members m
        WHERE m.join_date = (
            SELECT MIN(m2.join_date)
            FROM members m2
            WHERE m2.city = m.city
        )
        ORDER BY m.city;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q42 · Week 7 · Intermediate+ — CTE

    Use a CTE (`WITH`) to find each member's total spending (sum of `amount_paid` over all their bookings). Then list members whose total is **above the average total**: `first_name`, `total_spent`. Only members with bookings count. Sort by `total_spent` (largest first), then `first_name`.

    **Columns:** `first_name`, `total_spent`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > The CTE `spend` is a named temporary result. It is used twice: once in `FROM` and once inside the scalar subquery for the average.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        WITH spend AS (
            SELECT member_id, SUM(amount_paid) AS total_spent
            FROM bookings
            GROUP BY member_id
        )
        SELECT m.first_name, s.total_spent
        FROM spend s
        JOIN members m ON m.member_id = s.member_id
        WHERE s.total_spent > (SELECT AVG(total_spent) FROM spend)
        ORDER BY s.total_spent DESC, m.first_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 8
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q43 · Week 8 · Simple — Redundancy

    The table `class_signups_flat` repeats the class and trainer on every booking. For each `class_name`, show `trainer_name` and how many times this fact is stored (`times_stored`). Sort by `times_stored` (largest first), then `class_name`.

    **Columns:** `class_name`, `trainer_name`, `times_stored`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Every row above 1 is a copy of the same fact. Copies cost space and can disagree (next questions). In 3NF this fact is stored once, in `classes`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT class_name, trainer_name, COUNT(*) AS times_stored
        FROM class_signups_flat
        GROUP BY class_name, trainer_name
        ORDER BY times_stored DESC, class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q44 · Week 8 · Simple — Which column is a key?

    In `class_signups_flat`, show `total_rows`, `distinct_booking_ids` and `distinct_member_class_pairs` (different `(member_id, class_id)` pairs). Which one can be the primary key?

    **Columns:** `total_rows`, `distinct_booking_ids`, `distinct_member_class_pairs`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `booking_id` has 32 different values for 32 rows, so it is unique: a key. `(member_id, class_id)` has only 31 different pairs, because one member booked the same class twice: not a key. (`COUNT(DISTINCT member_id || '-' || class_id)` also works.)
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT COUNT(*)                                AS total_rows,
               COUNT(DISTINCT booking_id)              AS distinct_booking_ids,
               COUNT(DISTINCT (member_id, class_id))   AS distinct_member_class_pairs
        FROM class_signups_flat;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q45 · Week 8 · Intermediate — Update anomaly

    The rule (functional dependency) is: `trainer_name → trainer_specialty`. Find trainers who break it in the flat table: `trainer_name`, `specialties` (number of different specialties). Ignore rows with no trainer.

    **Columns:** `trainer_name`, `specialties`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > One trainer has two different specialties in the copies. That is an **update anomaly**: someone changed one copy, not all. In 3NF the specialty lives once, in `trainers`.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT trainer_name,
               COUNT(DISTINCT trainer_specialty) AS specialties
        FROM class_signups_flat
        WHERE trainer_name IS NOT NULL
        GROUP BY trainer_name
        HAVING COUNT(DISTINCT trainer_specialty) > 1;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q46 · Week 8 · Intermediate — Insertion anomaly

    The flat table only has rows for bookings. Which classes **cannot be stored** in it yet, because nobody booked them? Show `class_id`, `class_name` from `classes`. Use `NOT EXISTS`.

    **Columns:** `class_id`, `class_name`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > This is an **insertion anomaly**: a new class cannot be added until someone books it. A separate `classes` table fixes it.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT c.class_id, c.class_name
        FROM classes c
        WHERE NOT EXISTS (
            SELECT 1
            FROM class_signups_flat f
            WHERE f.class_id = c.class_id
        )
        ORDER BY c.class_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q47 · Week 8 · Intermediate+ — Decompose: a members table

    Create the table `nf_members(member_id, member_name, member_city)` from the flat table with `SELECT DISTINCT`. Then, in the same cell, show `flat_rows`, `nf_member_rows` and `distinct_member_ids` (from `nf_members`).

    **Columns:** `flat_rows`, `nf_member_rows`, `distinct_member_ids`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Each member is now stored once: 10 rows instead of 32. `nf_member_rows` = `distinct_member_ids`, so `member_id` is the key of the new table and the name and city depend on it alone (no partial or transitive dependency).
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        CREATE OR REPLACE TABLE nf_members AS
        SELECT DISTINCT member_id, member_name, member_city
        FROM class_signups_flat;

        SELECT (SELECT COUNT(*) FROM class_signups_flat)         AS flat_rows,
               (SELECT COUNT(*) FROM nf_members)                 AS nf_member_rows,
               (SELECT COUNT(DISTINCT member_id) FROM nf_members) AS distinct_member_ids;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q48 · Week 8 · Intermediate+ — Transitive dependency

    In the flat table, `booking_id → class_id → trainer_name → trainer_specialty`: the specialty depends on the key only **through** the trainer (a transitive dependency, not allowed in 3NF). Compare the stored specialty with the `trainers` table and list the wrong rows: `booking_id`, `trainer_name`, `stored_specialty`, `correct_specialty`.

    **Columns:** `booking_id`, `trainer_name`, `stored_specialty`, `correct_specialty`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > The 3NF fix is to keep only `trainer_id` in `classes` and the specialty in `trainers`. Then there is one copy, and it cannot disagree with itself.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT f.booking_id, f.trainer_name,
               f.trainer_specialty AS stored_specialty,
               t.specialty         AS correct_specialty
        FROM class_signups_flat f
        JOIN trainers t ON t.trainer_name = f.trainer_name
        WHERE f.trainer_specialty <> t.specialty
        ORDER BY f.booking_id;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 9
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q49 · Week 9 · Simple — ROW_NUMBER

    Number the classes from most to least expensive: `row_num`, `class_name`, `price`. For the same price, the smaller `class_id` comes first. Sort by `row_num`.

    **Columns:** `row_num`, `class_name`, `price`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `ROW_NUMBER()` gives 1, 2, 3, ... with no ties, even when the prices are equal.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT ROW_NUMBER() OVER (ORDER BY price DESC, class_id) AS row_num,
               class_name, price
        FROM classes
        ORDER BY row_num;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q50 · Week 9 · Simple — RANK vs DENSE_RANK

    Rank trainers by `hourly_rate` (highest first) with both functions: `trainer_name`, `hourly_rate`, `rnk` (RANK), `dense_rnk` (DENSE_RANK). Sort by `hourly_rate` (highest first), then `trainer_name`.

    **Columns:** `trainer_name`, `hourly_rate`, `rnk`, `dense_rnk`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Two trainers earn the same rate, so they share a rank. After the tie, `RANK` skips a number; `DENSE_RANK` does not.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT trainer_name, hourly_rate,
               RANK()       OVER (ORDER BY hourly_rate DESC) AS rnk,
               DENSE_RANK() OVER (ORDER BY hourly_rate DESC) AS dense_rnk
        FROM trainers
        ORDER BY hourly_rate DESC, trainer_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q51 · Week 9 · Intermediate — PARTITION BY

    Rank classes by `price` (highest first) **within each category** with `DENSE_RANK`: `category`, `class_name`, `price`, `price_rank`. Sort by `category`, `price_rank`, `class_name`.

    **Columns:** `category`, `class_name`, `price`, `price_rank`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `PARTITION BY category` restarts the ranking at 1 in every category.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT category, class_name, price,
               DENSE_RANK() OVER (PARTITION BY category ORDER BY price DESC)
                   AS price_rank
        FROM classes
        ORDER BY category, price_rank, class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q52 · Week 9 · Intermediate — Rank an aggregate

    Rank members by total `amount_paid` over all their bookings (highest first), ties share a rank (`RANK`): `first_name`, `total_spent`, `spend_rank`. Only members with bookings. Sort by `spend_rank`, then `first_name`.

    **Columns:** `first_name`, `total_spent`, `spend_rank`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Window functions run **after** `GROUP BY`, so you can rank by `SUM(...)` directly. (A CTE first, then `RANK()`, also works.)
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        SELECT m.first_name,
               SUM(b.amount_paid) AS total_spent,
               RANK() OVER (ORDER BY SUM(b.amount_paid) DESC) AS spend_rank
        FROM bookings b
        JOIN members m ON m.member_id = b.member_id
        GROUP BY m.member_id, m.first_name
        ORDER BY spend_rank, m.first_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q53 · Week 9 · Intermediate+ — Top 2 per group: why LIMIT cannot do it

    Show the **2 most expensive classes in each category**, ties included: `category`, `class_name`, `price`, `rnk`. Sort by `category`, `rnk`, `class_name`.

    **Columns:** `category`, `class_name`, `price`, `rnk`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `LIMIT 2` keeps 2 rows of the **whole** result, not 2 per category, and it can cut between two tied rows. A window function cannot be used in `WHERE`, so rank in a CTE first, then filter. Because of ties, the answer has 9 rows.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        WITH ranked AS (
            SELECT category, class_name, price,
                   RANK() OVER (PARTITION BY category ORDER BY price DESC) AS rnk
            FROM classes
        )
        SELECT category, class_name, price, rnk
        FROM ranked
        WHERE rnk <= 2
        ORDER BY category, rnk, class_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q54 · Week 9 · Intermediate+ — Latest row per group

    For each member who has bookings, show their **most recent** booking: `first_name`, `class_name`, `booking_date`. Sort by `first_name`.

    **Columns:** `first_name`, `class_name`, `booking_date`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `ROW_NUMBER()` per member, newest first, then keep `rn = 1`. This "latest row per group" pattern is very common.
    """)
    return


@app.cell
def _(mo, run):
    _df = run(r"""
        WITH ordered AS (
            SELECT b.member_id, b.class_id, b.booking_date,
                   ROW_NUMBER() OVER (PARTITION BY b.member_id
                                      ORDER BY b.booking_date DESC) AS rn
            FROM bookings b
        )
        SELECT m.first_name, c.class_name, o.booking_date
        FROM ordered o
        JOIN members m ON m.member_id = o.member_id
        JOIN classes c ON c.class_id = o.class_id
        WHERE o.rn = 1
        ORDER BY m.first_name;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Week 10
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q55 · Week 10 · Simple — ROLLBACK

    Start a transaction, add **25.00** to member 4's wallet, then **ROLLBACK**. In the same cell, show member 4's `member_id` and `balance`.

    Every Week 10 cell starts with `reset_wallets()`, which rebuilds `wallets` and `w_bookings` from scratch. Keep that line.

    **Columns:** `member_id`, `balance`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `ROLLBACK` undoes every change since `BEGIN`. The balance is still 0.00.
    """)
    return


@app.cell
def _(mo, reset_wallets, run):
    reset_wallets()
    _df = run(r"""
        BEGIN TRANSACTION;
        UPDATE wallets SET balance = balance + 25 WHERE member_id = 4;
        ROLLBACK;

        SELECT member_id, balance FROM wallets WHERE member_id = 4;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q56 · Week 10 · Simple — COMMIT

    Same as the last question, but end with **COMMIT**. Show member 4's `member_id` and `balance`.

    Every Week 10 cell starts with `reset_wallets()`, which rebuilds `wallets` and `w_bookings` from scratch. Keep that line.

    **Columns:** `member_id`, `balance`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > `COMMIT` makes the change permanent (durability): the balance is now 25.00.
    """)
    return


@app.cell
def _(mo, reset_wallets, run):
    reset_wallets()
    _df = run(r"""
        BEGIN TRANSACTION;
        UPDATE wallets SET balance = balance + 25 WHERE member_id = 4;
        COMMIT;

        SELECT member_id, balance FROM wallets WHERE member_id = 4;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q57 · Week 10 · Intermediate — A transfer

    In one transaction, move **30.00** from member 3's wallet to member 1's wallet and commit. Then show `member_1`, `member_3` (their balances) and `total_balance` (sum of all wallets).

    Every Week 10 cell starts with `reset_wallets()`, which rebuilds `wallets` and `w_bookings` from scratch. Keep that line.

    **Columns:** `member_1`, `member_3`, `total_balance`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Both updates succeed or neither does (atomicity). Money moved, but the total is still 280.00 (consistency).
    """)
    return


@app.cell
def _(mo, reset_wallets, run):
    reset_wallets()
    _df = run(r"""
        BEGIN TRANSACTION;
        UPDATE wallets SET balance = balance - 30 WHERE member_id = 3;
        UPDATE wallets SET balance = balance + 30 WHERE member_id = 1;
        COMMIT;

        SELECT (SELECT balance FROM wallets WHERE member_id = 1) AS member_1,
               (SELECT balance FROM wallets WHERE member_id = 3) AS member_3,
               SUM(balance)                                      AS total_balance
        FROM wallets;
    """)
    _df
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q58 · Week 10 · Intermediate — Which constraint stops it?

    `wallets.member_id` is the primary key and references `members`; `balance` is `NOT NULL` with `CHECK (balance >= 0)`. Which `INSERT`s are **rejected**, and by which constraint?

    Run one `INSERT` at a time. `try_sql` rolls it back.

    A) `INSERT INTO wallets VALUES (6, 40.00);`

    B) `INSERT INTO wallets VALUES (2, 10.00);`

    C) `INSERT INTO wallets VALUES (7, -5.00);`

    D) `INSERT INTO wallets VALUES (8, NULL);`

    E) `INSERT INTO wallets VALUES (99, 10.00);`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Only **A** is accepted. **B**: member 2 already has a wallet (primary key). **C**: negative balance (`CHECK`). **D**: `NULL` balance (`NOT NULL`). **E**: member 99 does not exist (foreign key).
    """)
    return


@app.cell
def _(mo, reset_wallets, try_sql):
    reset_wallets()
    _rows = []
    for _label, _sql in [
        ("A", r"""
        INSERT INTO wallets VALUES (6, 40.00);
    """),
        ("B", r"""
        INSERT INTO wallets VALUES (2, 10.00);
    """),
        ("C", r"""
        INSERT INTO wallets VALUES (7, -5.00);
    """),
        ("D", r"""
        INSERT INTO wallets VALUES (8, NULL);
    """),
        ("E", r"""
        INSERT INTO wallets VALUES (99, 10.00);
    """)
    ]:
        _rows.append(f"| {_label} | {try_sql(_sql)} |")
    mo.md("| Option | Result |\n|---|---|\n" + "\n".join(_rows))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q59 · Week 10 · Intermediate+ — A failed transfer is undone

    Member 2 has 30.00. Try to move **60.00** from member 2 to member 5 in one transaction: first add 60 to member 5, then subtract 60 from member 2, then `COMMIT`. In a second step, show `member_id` and `balance` for members 2 and 5 (sorted by `member_id`).

    Every Week 10 cell starts with `reset_wallets()`, which rebuilds `wallets` and `w_bookings` from scratch. Keep that line.

    **Columns:** `member_id`, `balance`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > The second `UPDATE` breaks `CHECK (balance >= 0)`. The transaction fails and is rolled back, so the +60 for member 5 is undone too. Both balances are unchanged (see the table). This is **atomicity**: all or nothing.
    """)
    return


@app.cell
def _(mo, reset_wallets, run):
    reset_wallets()
    _step1 = run(r"""
        BEGIN TRANSACTION;
        UPDATE wallets SET balance = balance + 60 WHERE member_id = 5;
        UPDATE wallets SET balance = balance - 60 WHERE member_id = 2;
        COMMIT;
    """)
    _df = run(r"""
        SELECT member_id, balance
        FROM wallets
        WHERE member_id IN (2, 5)
        ORDER BY member_id;
    """)
    mo.vstack([_step1, _df])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q60 · Week 10 · Intermediate+ — Book and pay, all or nothing

    Member 5 books a class for **25.00**. In one transaction: subtract 25 from member 5's wallet, then insert the booking into `w_bookings`. **Step 1:** do it with `class_id` **999** (does not exist). **Step 2:** do it again with `class_id` **110**. **Step 3:** show `member_5_balance` and `paid_bookings` (rows in `w_bookings`).

    Every Week 10 cell starts with `reset_wallets()`, which rebuilds `wallets` and `w_bookings` from scratch. Keep that line.

    **Columns:** `member_5_balance`, `paid_bookings`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Answer**
    >
    > Step 1 fails on the foreign key, so the payment is rolled back too: member 5 is not charged for a booking that does not exist. Step 2 works. In the end member 5 has 95.00 and there is 1 paid booking: charged exactly once.
    """)
    return


@app.cell
def _(mo, reset_wallets, run):
    reset_wallets()
    _step1 = run(r"""
        BEGIN TRANSACTION;
        UPDATE wallets SET balance = balance - 25 WHERE member_id = 5;
        INSERT INTO w_bookings VALUES (1, 5, 999, 25.00);
        COMMIT;
    """)
    _step2 = run(r"""
        BEGIN TRANSACTION;
        UPDATE wallets SET balance = balance - 25 WHERE member_id = 5;
        INSERT INTO w_bookings VALUES (1, 5, 110, 25.00);
        COMMIT;
    """)
    _df = run(r"""
        SELECT (SELECT balance FROM wallets WHERE member_id = 5) AS member_5_balance,
               (SELECT COUNT(*) FROM w_bookings)                AS paid_bookings;
    """)
    mo.vstack([_step1, _step2, _df])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    *OMIS 105 — Introduction to Database Management Systems — Fall 2026*
    """)
    return


if __name__ == "__main__":
    app.run()
