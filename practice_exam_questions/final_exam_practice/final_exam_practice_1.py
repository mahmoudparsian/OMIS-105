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


    def check(df, rows, columns):
        """Compare a result with the expected row count and column names."""
        if not hasattr(df, "columns"):
            return mo.md("")
        got = [c.lower() for c in df.columns]
        if got == ["todo"]:
            return mo.callout(mo.md("Not answered yet."), kind="neutral")
        problems = []
        if len(df) != rows:
            problems.append(f"expected **{rows}** rows, got **{len(df)}**")
        if got != [c.lower() for c in columns]:
            problems.append(f"expected columns `{', '.join(columns)}`, "
                            f"got `{', '.join(df.columns)}`")
        if problems:
            return mo.callout(mo.md("Not yet: " + "; ".join(problems) + "."),
                              kind="warn")
        return mo.callout(mo.md(f"Row count and columns match ({rows} rows). "
                                "Now check the values."), kind="success")
    return check, reset_wallets, run, try_sql


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # OMIS 105 — Final Exam Practice 1 (Weeks 1–10)

    **Course:** OMIS 105 — Introduction to Database Management Systems
    **Instructor:** Dr. Mahmoud Parsian
    **Database:** Bronco Fitness Club (built in memory by this notebook)

    ---

    ### How to practice

    1. **Answer each question on paper first.** Then check yourself in the
       SQL cell under it: replace `SELECT 'not answered yet' AS todo;`
       with your query.
    2. A box under the result says whether your **row count and column
       names** are right. Green means the *shape* is right; still look at
       the values.
    3. A SQL error shows in a red box and never breaks the other cells.
    4. Week 2 Q11 and Week 10 Q58 test `INSERT`s: `try_sql` runs your
       statement and then **rolls it back**, so the data never changes.
    5. Stuck? The answers are in `final_exam_practice_1_answer_key.py`.
       Try first: you learn much more that way.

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


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q1: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['first_name', 'last_name', 'plan'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q2 · Week 1 · Simple — Top 3 by price

    Show the **3 most expensive** classes: `class_name` and `price`, most expensive first. If two classes have the same price, show the smaller `class_id` first.

    **Columns:** `class_name`, `price`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q2: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 3, ['class_name', 'price'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q3 · Week 1 · Intermediate — Pattern matching with LIKE

    List the `first_name` and `email` of members whose email ends with **`@gmail.com`**. Sort by `first_name`.

    **Columns:** `first_name`, `email`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q3: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 5, ['first_name', 'email'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q4 · Week 1 · Intermediate — DISTINCT with a date range

    Which **different cities** do members who joined in **2025** live in? Use `BETWEEN`. Show one column, `city`, sorted A to Z.

    **Columns:** `city`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q4: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['city'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q5 · Week 1 · Intermediate+ — AND / OR and parentheses

    List **Premium** members who live in **Santa Clara or San Jose**: `first_name`, `city`, `plan`. Sort by `first_name`.

    **Columns:** `first_name`, `city`, `plan`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q5: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['first_name', 'city', 'plan'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q6 · Week 1 · Intermediate+ — NOT LIKE and NULL

    List members who **have** an email that is **not** an `scu.edu` address and who joined on or after **2024-07-01**: `first_name`, `email`, `join_date`. Sort by `join_date`.

    **Columns:** `first_name`, `email`, `join_date`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q6: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 5, ['first_name', 'email', 'join_date'])])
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


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q7: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['city', 'member_count'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q8 · Week 2 · Simple — HAVING

    Which class **categories** have **at least 2** classes? Show `category` and `class_count`, sorted by `category`.

    **Columns:** `category`, `class_count`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q8: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 3, ['category', 'class_count'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q9 · Week 2 · Intermediate — GROUP BY with a NULL filter

    For each `trainer_id` in `classes`, show the number of classes (`class_count`) and the average price rounded to 2 decimals (`avg_price`). Ignore classes with no trainer. Keep only trainers who teach **2 or more** classes. Sort by `trainer_id`.

    **Columns:** `trainer_id`, `class_count`, `avg_price`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q9: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['trainer_id', 'class_count', 'avg_price'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q10 · Week 2 · Intermediate — WHERE and HAVING together

    Look only at **attended** bookings. For each `class_id`, show the total `amount_paid` as `total_paid`. Keep classes whose total is **40 or more**. Sort by `total_paid` (largest first), then `class_id`.

    **Columns:** `class_id`, `total_paid`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q10: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 6, ['class_id', 'total_paid'])])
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


@app.cell
def _(mo, try_sql):
    mo.md(try_sql(r"""
        -- Q11: paste ONE of the INSERT statements here
        SELECT 'not answered yet' AS todo;
    """))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q12 · Week 2 · Intermediate+ — GROUP BY two columns

    Count members for each **city and plan** pair. Show `city`, `plan`, `member_count`; keep only pairs with **2 or more** members. Sort by `city`, then `plan`.

    **Columns:** `city`, `plan`, `member_count`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q12: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['city', 'plan', 'member_count'])])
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


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q13: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 10, ['class_name', 'price', 'band'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q14 · Week 3 · Simple — String functions

    For members in **Santa Clara**, show `full_name` (first name, a space, then the last name in CAPITALS) and `name_length` (the number of characters in `first_name || ' ' || last_name`). Sort by `full_name`.

    **Columns:** `full_name`, `name_length`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q14: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['full_name', 'name_length'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q15 · Week 3 · Intermediate — YEAR() and GROUP BY

    How many members joined in each year? Show `join_year` and `new_members`, sorted by `join_year`.

    **Columns:** `join_year`, `new_members`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q15: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['join_year', 'new_members'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q16 · Week 3 · Intermediate — CASE inside an aggregate

    For each `class_id` that has bookings, count the `attended` bookings (`attended`) and the `cancelled` bookings (`cancelled`). Use `SUM(CASE ...)`. Sort by `class_id`.

    **Columns:** `class_id`, `attended`, `cancelled`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q16: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 9, ['class_id', 'attended', 'cancelled'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q17 · Week 3 · Intermediate+ — Email domains

    Count members per email **domain** (the part after `@`). Show `domain` and `member_count`. Members with no email go in a group called `no email`. Sort by `member_count` (largest first), then `domain`.

    **Columns:** `domain`, `member_count`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q17: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['domain', 'member_count'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q18 · Week 3 · Intermediate+ — Computed column + CASE label

    For each member, show `first_name`, `join_date`, `years` (= 2026 minus the join year) and `loyalty`: `Loyal` if years >= 3, `Regular` if years >= 1, else `New`. Sort by `join_date`.

    **Columns:** `first_name`, `join_date`, `years`, `loyalty`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q18: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 12, ['first_name', 'join_date', 'years', 'loyalty'])])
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


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q19: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['total_members', 'members_with_email', 'members_without_email'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q20 · Week 4 · Simple — MIN, MAX, AVG

    Show the cheapest (`min_price`), most expensive (`max_price`) and average (`avg_price`, rounded to 2 decimals) class price.

    **Columns:** `min_price`, `max_price`, `avg_price`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q20: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['min_price', 'max_price', 'avg_price'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q21 · Week 4 · Intermediate — Aggregate per status

    For each booking `status`, show the number of bookings (`bookings`) and the total `amount_paid` (`total_paid`). Sort by `bookings` (largest first).

    **Columns:** `status`, `bookings`, `total_paid`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q21: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 3, ['status', 'bookings', 'total_paid'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q22 · Week 4 · Intermediate — First join: revenue per class

    Join `bookings` and `classes` to show the revenue per class: `class_name` and `revenue` (sum of `amount_paid`). Sort by `revenue` (largest first), then `class_name`.

    **Columns:** `class_name`, `revenue`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q22: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 9, ['class_name', 'revenue'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q23 · Week 4 · Intermediate+ — HAVING on an average

    For each `category`, show `class_count` and `avg_price` (rounded to 2 decimals). Keep only categories whose average price is **above 16**. Sort by `avg_price` (largest first).

    **Columns:** `category`, `class_count`, `avg_price`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q23: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 3, ['category', 'class_count', 'avg_price'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q24 · Week 4 · Intermediate+ — COUNT(DISTINCT ...)

    Find classes where some member booked **more than once**: show `class_name`, `bookings` (all bookings) and `members` (different members). Keep only classes where `bookings` > `members`.

    **Columns:** `class_name`, `bookings`, `members`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q24: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['class_name', 'bookings', 'members'])])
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


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q25: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 12, ['member_id', 'first_name', 'bookings'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q26 · Week 5 · Simple — Find the missing: LEFT JOIN + IS NULL

    Which members have **never** made a booking? Show `member_id`, `first_name`, `last_name`, sorted by `member_id`.

    **Columns:** `member_id`, `first_name`, `last_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q26: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 2, ['member_id', 'first_name', 'last_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q27 · Week 5 · Intermediate — COALESCE for a missing trainer

    List every class with its trainer: `class_name`, `trainer_name`. If a class has no trainer, show `TBD`. Sort by `class_name`.

    **Columns:** `class_name`, `trainer_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q27: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 10, ['class_name', 'trainer_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q28 · Week 5 · Intermediate — Classes nobody booked

    Which classes have **no bookings at all**? Show `class_id` and `class_name`.

    **Columns:** `class_id`, `class_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q28: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['class_id', 'class_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q29 · Week 5 · Intermediate+ — Totals that show 0, not NULL

    For **every** class, show `class_name`, `bookings` (count) and `revenue` (sum of `amount_paid`). A class with no bookings must show 0 for **both**. Sort by `revenue` (largest first), then `class_name`.

    **Columns:** `class_name`, `bookings`, `revenue`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q29: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 10, ['class_name', 'bookings', 'revenue'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q30 · Week 5 · Intermediate+ — Filter in ON, not in WHERE

    Show **every** member with their number of **attended** bookings: `first_name`, `attended`. Members with no attended booking must show 0. Sort by `attended` (largest first), then `first_name`.

    **Columns:** `first_name`, `attended`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q30: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 12, ['first_name', 'attended'])])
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


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q31: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 9, ['class_name', 'trainer_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q32 · Week 6 · Simple — RIGHT JOIN

    Use a **RIGHT JOIN** from `classes` to `trainers` to list **every trainer** and the classes they teach: `trainer_name`, `class_name`. Sort by `trainer_name`, then `class_name`.

    **Columns:** `trainer_name`, `class_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q32: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 10, ['trainer_name', 'class_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q33 · Week 6 · Intermediate — Anti-join

    Which trainers teach **no class**? Show `trainer_name` and `specialty`.

    **Columns:** `trainer_name`, `specialty`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q33: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['trainer_name', 'specialty'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q34 · Week 6 · Intermediate — Self-join

    Show each trainer with their manager: `trainer_name`, `manager_name`. The head trainer has no manager: show `none`. Sort by `trainer_name`.

    **Columns:** `trainer_name`, `manager_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q34: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 6, ['trainer_name', 'manager_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q35 · Week 6 · Intermediate+ — Three tables, one optional

    For **attended** bookings in **March 2026**, show `booking_date`, `member_name` (first + space + last), `class_name` and `trainer_name` (`TBD` if the class has no trainer). Sort by `booking_date`.

    **Columns:** `booking_date`, `member_name`, `class_name`, `trainer_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q35: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 5, ['booking_date', 'member_name', 'class_name', 'trainer_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q36 · Week 6 · Intermediate+ — Four tables with zeros

    For **every** trainer, count the **different members** who **attended** one of their classes: `trainer_name`, `members_taught`. Trainers with none show 0. Sort by `members_taught` (largest first), then `trainer_name`.

    **Columns:** `trainer_name`, `members_taught`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q36: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 6, ['trainer_name', 'members_taught'])])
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


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q37: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['class_name', 'price'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q38 · Week 7 · Simple — IN with a subquery

    Using `IN` (no join), list members who booked **at least one Yoga** class: `first_name`, `last_name`. Sort by `first_name`.

    **Columns:** `first_name`, `last_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q38: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 5, ['first_name', 'last_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q39 · Week 7 · Intermediate — The NOT IN trap

    Which members have **never referred** anyone (their `member_id` never appears in `referred_by`)? Show `member_id` and `first_name`, sorted by `member_id`. Careful: `referred_by` contains `NULL`s.

    **Columns:** `member_id`, `first_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q39: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 7, ['member_id', 'first_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q40 · Week 7 · Intermediate — EXISTS

    Using `EXISTS`, list classes that have **at least one no-show**: `class_id`, `class_name`. Sort by `class_id`.

    **Columns:** `class_id`, `class_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q40: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 3, ['class_id', 'class_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q41 · Week 7 · Intermediate+ — Correlated subquery

    For each city, find the member(s) who joined **first** in that city: `city`, `first_name`, `join_date`. Use a correlated subquery. Sort by `city`.

    **Columns:** `city`, `first_name`, `join_date`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q41: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 4, ['city', 'first_name', 'join_date'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q42 · Week 7 · Intermediate+ — CTE

    Use a CTE (`WITH`) to find each member's total spending (sum of `amount_paid` over all their bookings). Then list members whose total is **above the average total**: `first_name`, `total_spent`. Only members with bookings count. Sort by `total_spent` (largest first), then `first_name`.

    **Columns:** `first_name`, `total_spent`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q42: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 5, ['first_name', 'total_spent'])])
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


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q43: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 9, ['class_name', 'trainer_name', 'times_stored'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q44 · Week 8 · Simple — Which column is a key?

    In `class_signups_flat`, show `total_rows`, `distinct_booking_ids` and `distinct_member_class_pairs` (different `(member_id, class_id)` pairs). Which one can be the primary key?

    **Columns:** `total_rows`, `distinct_booking_ids`, `distinct_member_class_pairs`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q44: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['total_rows', 'distinct_booking_ids', 'distinct_member_class_pairs'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q45 · Week 8 · Intermediate — Update anomaly

    The rule (functional dependency) is: `trainer_name → trainer_specialty`. Find trainers who break it in the flat table: `trainer_name`, `specialties` (number of different specialties). Ignore rows with no trainer.

    **Columns:** `trainer_name`, `specialties`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q45: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['trainer_name', 'specialties'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q46 · Week 8 · Intermediate — Insertion anomaly

    The flat table only has rows for bookings. Which classes **cannot be stored** in it yet, because nobody booked them? Show `class_id`, `class_name` from `classes`. Use `NOT EXISTS`.

    **Columns:** `class_id`, `class_name`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q46: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['class_id', 'class_name'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q47 · Week 8 · Intermediate+ — Decompose: a members table

    Create the table `nf_members(member_id, member_name, member_city)` from the flat table with `SELECT DISTINCT`. Then, in the same cell, show `flat_rows`, `nf_member_rows` and `distinct_member_ids` (from `nf_members`).

    **Columns:** `flat_rows`, `nf_member_rows`, `distinct_member_ids`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q47: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['flat_rows', 'nf_member_rows', 'distinct_member_ids'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q48 · Week 8 · Intermediate+ — Transitive dependency

    In the flat table, `booking_id → class_id → trainer_name → trainer_specialty`: the specialty depends on the key only **through** the trainer (a transitive dependency, not allowed in 3NF). Compare the stored specialty with the `trainers` table and list the wrong rows: `booking_id`, `trainer_name`, `stored_specialty`, `correct_specialty`.

    **Columns:** `booking_id`, `trainer_name`, `stored_specialty`, `correct_specialty`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q48: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['booking_id', 'trainer_name', 'stored_specialty', 'correct_specialty'])])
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


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q49: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 10, ['row_num', 'class_name', 'price'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q50 · Week 9 · Simple — RANK vs DENSE_RANK

    Rank trainers by `hourly_rate` (highest first) with both functions: `trainer_name`, `hourly_rate`, `rnk` (RANK), `dense_rnk` (DENSE_RANK). Sort by `hourly_rate` (highest first), then `trainer_name`.

    **Columns:** `trainer_name`, `hourly_rate`, `rnk`, `dense_rnk`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q50: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 6, ['trainer_name', 'hourly_rate', 'rnk', 'dense_rnk'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q51 · Week 9 · Intermediate — PARTITION BY

    Rank classes by `price` (highest first) **within each category** with `DENSE_RANK`: `category`, `class_name`, `price`, `price_rank`. Sort by `category`, `price_rank`, `class_name`.

    **Columns:** `category`, `class_name`, `price`, `price_rank`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q51: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 10, ['category', 'class_name', 'price', 'price_rank'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q52 · Week 9 · Intermediate — Rank an aggregate

    Rank members by total `amount_paid` over all their bookings (highest first), ties share a rank (`RANK`): `first_name`, `total_spent`, `spend_rank`. Only members with bookings. Sort by `spend_rank`, then `first_name`.

    **Columns:** `first_name`, `total_spent`, `spend_rank`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q52: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 10, ['first_name', 'total_spent', 'spend_rank'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q53 · Week 9 · Intermediate+ — Top 2 per group: why LIMIT cannot do it

    Show the **2 most expensive classes in each category**, ties included: `category`, `class_name`, `price`, `rnk`. Sort by `category`, `rnk`, `class_name`.

    **Columns:** `category`, `class_name`, `price`, `rnk`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q53: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 9, ['category', 'class_name', 'price', 'rnk'])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Q54 · Week 9 · Intermediate+ — Latest row per group

    For each member who has bookings, show their **most recent** booking: `first_name`, `class_name`, `booking_date`. Sort by `first_name`.

    **Columns:** `first_name`, `class_name`, `booking_date`
    """)
    return


@app.cell
def _(check, mo, run):
    _df = run(r"""
        -- Q54: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 10, ['first_name', 'class_name', 'booking_date'])])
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


@app.cell
def _(check, mo, reset_wallets, run):
    reset_wallets()
    _df = run(r"""
        -- Q55: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['member_id', 'balance'])])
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


@app.cell
def _(check, mo, reset_wallets, run):
    reset_wallets()
    _df = run(r"""
        -- Q56: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['member_id', 'balance'])])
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


@app.cell
def _(check, mo, reset_wallets, run):
    reset_wallets()
    _df = run(r"""
        -- Q57: write your query here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_df, check(_df, 1, ['member_1', 'member_3', 'total_balance'])])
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


@app.cell
def _(mo, reset_wallets, try_sql):
    reset_wallets()
    mo.md(try_sql(r"""
        -- Q58: paste ONE of the INSERT statements here
        SELECT 'not answered yet' AS todo;
    """))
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


@app.cell
def _(check, mo, reset_wallets, run):
    reset_wallets()
    _step1 = run(r"""
        -- Q59 step 1: write your SQL here
        SELECT 'not answered yet' AS todo;
    """)
    _df = run(r"""
        -- Q59 step 2: write your SQL here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_step1, _df, check(_df, 2, ['member_id', 'balance'])])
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


@app.cell
def _(check, mo, reset_wallets, run):
    reset_wallets()
    _step1 = run(r"""
        -- Q60 step 1: write your SQL here
        SELECT 'not answered yet' AS todo;
    """)
    _step2 = run(r"""
        -- Q60 step 2: write your SQL here
        SELECT 'not answered yet' AS todo;
    """)
    _df = run(r"""
        -- Q60 step 3: write your SQL here
        SELECT 'not answered yet' AS todo;
    """)
    mo.vstack([_step1, _step2, _df, check(_df, 1, ['member_5_balance', 'paid_bookings'])])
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
