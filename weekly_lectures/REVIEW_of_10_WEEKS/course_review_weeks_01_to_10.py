import marimo

__generated_with = "0.24.2"
app = marimo.App(width="medium", sql_output="pandas")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## OMIS 105 — Course Review: Weeks 1 to 10 in one Notebook

    * **OMIS 105 — Introduction to Database Management Systems**
    * * December 3, the last class before the final exam

    One database, **ShopSmart** (an online store), and one section per week. Every
    query answers a business question, written above it in one sentence. Every number
    in the text comes from running the query.

    | Week | Topic | Section below |
    |---|---|---|
    | 1 | Database foundations | 1 |
    | 2 | Relational modeling: keys and relationships | 2 |
    | 3 | SQL basics: `SELECT`, `WHERE` (`AND`/`OR`, `IN`, `BETWEEN`, `LIKE`), `ORDER BY`, `CASE`, `NULL`, `COALESCE`, CRUD, `ENUM`, sequences | 3 |
    | 4 | Aggregation: `COUNT` (3 kinds), `GROUP BY`, `HAVING`; how a `SELECT` query is executed | 4 |
    | 5 | Joins: the **3 joins** side by side (`INNER`, `LEFT`, `RIGHT`), "rows without a match" | 5 |
    | 6 | Joins II: 3+ tables, `ON` vs. `WHERE` in a `LEFT JOIN`, self-join | 6 |
    | 7 | Subqueries and CTEs (and the `NOT IN` trap, for real) | 7 |
    | 8 | Database design: 1NF, 2NF, 3NF | 8 |
    | 9 | Ranking functions: `ROW_NUMBER`, `RANK`, `DENSE_RANK`, top N per group, ranking vs. `LIMIT` | 9 |
    | 10 | Transactions and ACID | 10 |
    | — | **The 10 most common mistakes** · **Practice questions** (answers hidden) · checklist | end |

    **Revenue** in this notebook always means `quantity × unit_price` from
    `order_items` (what was sold).

    **How to use it:** run it with `marimo edit course_review_weeks_01_to_10.py`
    from this folder. Change a query, and its result updates at once. Before you
    open an answer in the practice section, write your own query first.

    ---

    *OMIS 105 — Introduction to Database Management Systems — Fall 2026*
    """)
    return


@app.cell
def _():
    from pathlib import Path

    import duckdb
    import matplotlib.pyplot as plt
    import pandas as pd

    DATA_DIR = Path(__file__).parent / "data"
    con = duckdb.connect()  # an in-memory database

    # Week 2: create every table WITH its keys, then load the CSV data.
    # Parents first (categories, customers, suppliers), then the tables that reference them.
    con.execute("""
        CREATE TABLE categories (
            category_id   INTEGER PRIMARY KEY,
            category_name VARCHAR NOT NULL,
            description   VARCHAR
        )
    """)
    con.execute("""
        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            first_name  VARCHAR NOT NULL,
            last_name   VARCHAR NOT NULL,
            email       VARCHAR,
            city        VARCHAR,
            state       VARCHAR,
            join_date   DATE
        )
    """)
    con.execute("""
        CREATE TABLE suppliers (
            supplier_id   INTEGER PRIMARY KEY,
            supplier_name VARCHAR NOT NULL,
            email         VARCHAR,
            city          VARCHAR,
            state         VARCHAR,
            partner_since DATE
        )
    """)
    con.execute("""
        CREATE TABLE products (
            product_id     INTEGER PRIMARY KEY,
            product_name   VARCHAR NOT NULL,
            category_id    INTEGER REFERENCES categories(category_id),
            price          DECIMAL(10, 2) NOT NULL CHECK (price > 0),
            stock_quantity INTEGER NOT NULL CHECK (stock_quantity >= 0)
        )
    """)
    con.execute("""
        CREATE TABLE orders (
            order_id     INTEGER PRIMARY KEY,
            customer_id  INTEGER NOT NULL REFERENCES customers(customer_id),
            order_date   DATE NOT NULL,
            status       VARCHAR NOT NULL,
            total_amount DECIMAL(10, 2)
        )
    """)
    con.execute("""
        CREATE TABLE order_items (
            item_id    INTEGER PRIMARY KEY,
            order_id   INTEGER NOT NULL REFERENCES orders(order_id),
            product_id INTEGER NOT NULL REFERENCES products(product_id),
            quantity   INTEGER NOT NULL CHECK (quantity > 0),
            unit_price DECIMAL(10, 2) NOT NULL
        )
    """)
    con.execute("""
        CREATE TABLE shipping (
            shipping_id   INTEGER PRIMARY KEY,
            order_id      INTEGER NOT NULL REFERENCES orders(order_id),
            carrier       VARCHAR NOT NULL,
            ship_date     DATE NOT NULL,
            delivery_date DATE,                    -- NULL = not delivered yet
            shipping_cost DECIMAL(10, 2)
        )
    """)
    con.execute("""
        CREATE TABLE reviews (
            review_id   INTEGER PRIMARY KEY,
            product_id  INTEGER NOT NULL REFERENCES products(product_id),
            customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
            rating      INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
            review_text VARCHAR,
            review_date DATE
        )
    """)
    con.execute("""
        CREATE TABLE product_suppliers (
            product_id  INTEGER REFERENCES products(product_id),
            supplier_id INTEGER REFERENCES suppliers(supplier_id),
            cost_price  DECIMAL(10, 2),
            PRIMARY KEY (product_id, supplier_id)  -- a composite key
        )
    """)
    for _table in ["categories", "customers", "suppliers", "products", "orders",
                   "order_items", "shipping", "reviews", "product_suppliers"]:
        con.execute(f"INSERT INTO {_table} SELECT * FROM read_csv('{DATA_DIR}/{_table}.csv')")

    def sql(query, params=None):
        """Run a query and return the result as a table."""
        return con.execute(query, params or []).fetchdf()

    def run(statements):
        """Run statements one by one; return a transcript (✅ / ❌ with DuckDB's answer)."""
        rows = []
        for statement in statements:
            try:
                result = con.execute(statement).fetchall()
                word = statement.split()[0].upper()
                if word in ("UPDATE", "INSERT", "DELETE"):
                    answer = f"{result[0][0]} row(s) changed"
                elif word == "SELECT":
                    answer = " | ".join(", ".join(str(v) for v in row) for row in result)
                else:
                    answer = "OK"
                rows.append(("✅", " ".join(statement.split()), answer))
            except Exception as e:
                rows.append(("❌", " ".join(statement.split()), str(e).splitlines()[0]))
        return pd.DataFrame(rows, columns=["", "statement", "DuckDB says"])

    # A tiny second database (the Week 5 employees/departments example), kept apart
    # from ShopSmart so every join result fits on the screen.
    toy = duckdb.connect()
    toy.execute("""
        CREATE TABLE departments (
            dept_id   INTEGER PRIMARY KEY,
            dept_name VARCHAR NOT NULL
        )
    """)
    toy.execute("""
        CREATE TABLE employees (
            emp_id   INTEGER PRIMARY KEY,
            emp_name VARCHAR NOT NULL,
            salary   INTEGER,
            dept_id  INTEGER REFERENCES departments(dept_id)  -- NULL = no department yet
        )
    """)
    toy.execute("""
        INSERT INTO departments VALUES
            (10, 'Engineering'), (20, 'Marketing'), (30, 'Sales'), (40, 'Finance')
    """)
    toy.execute("""
        INSERT INTO employees VALUES
            (1, 'Alice',   65000, 10),
            (2, 'Bob',     78000, 20),
            (3, 'Rafa',    82000, 20),
            (4, 'Charlie', 75000, 10),
            (5, 'Diana',   70000, NULL),
            (6, 'Jane',    80000, NULL)
    """)

    def toy_sql(query):
        """Run a query on the small employees/departments database."""
        return toy.execute(query).fetchdf()

    return con, pd, plt, run, sql, toy_sql


@app.cell
def _(sql):
    sql("SELECT * FROM products")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Week 1: A first look at the database

    A **database** is a set of **tables**; a table has **rows** and **columns**.

    **Which tables does ShopSmart have, and how many rows does each one hold?**
    """)
    return


@app.cell
def _(con, pd):
    _rows = []
    for (_name,) in con.execute("SHOW TABLES").fetchall():
        _rows.append((_name, con.execute(f"SELECT COUNT(*) FROM {_name}").fetchall()[0][0]))
    pd.DataFrame(_rows, columns=["table_name", "num_rows"])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **What are the columns of `customers`, and what type is each one?** (`DESCRIBE`)
    """)
    return


@app.cell
def _(sql):
    sql("DESCRIBE customers")[["column_name", "column_type", "null", "key"]]
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Week 2: Keys and relationships

    - A **primary key** identifies each row: unique, never `NULL`.
    - A **foreign key** (`REFERENCES`) links a row to a row in another table.
    - **One-to-One**
    - **One-to-many (1:N):** one customer → many orders (`orders.customer_id`).
    - **Many-to-many (M:N):** a product has many suppliers, and a supplier supplies
      many products. It needs a **link table**, `product_suppliers`, whose primary key
      is the pair `(product_id, supplier_id)`.

    **Which foreign keys connect the 9 tables?**
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT table_name, constraint_text
        FROM duckdb_constraints()
        WHERE constraint_type = 'FOREIGN KEY'
        ORDER BY table_name, constraint_text
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Which suppliers supply product 1, and at what cost price?** (the M:N link table)
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT product_id, supplier_id, cost_price
        FROM product_suppliers
        WHERE product_id = 1
        ORDER BY supplier_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **The keys protect the data.** Each statement below breaks a key, so the database
    rejects it: a second customer 1, and an order for customer 999, who does not exist.
    """)
    return


@app.cell
def _(run):
    run([
        "INSERT INTO customers VALUES (1, 'Copy', 'Cat', NULL, NULL, NULL, NULL)",
        "INSERT INTO orders VALUES (999, 999, DATE '2025-02-01', 'processing', 10.00)",
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Week 3: SQL basics

    **List the 5 most expensive products: name and price, most expensive first
    (ties broken by `product_id`).**
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT product_id, product_name, price
        FROM products
        ORDER BY price DESC, product_id
        LIMIT 5
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **A computed column with an alias: which 5 products tie up the most money in
    stock (`price × stock_quantity`)?** `AS stock_value` names the new column, and
    `ORDER BY` can use that name.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT product_id, product_name, price, stock_quantity,
               price * stock_quantity AS stock_value
        FROM products
        ORDER BY stock_value DESC, product_id
        LIMIT 5
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **In which states do our customers live?** (each state once: `DISTINCT`)
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT DISTINCT state
        FROM customers
        ORDER BY state
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Which Electronics (category 1) or Sports (category 5) products cost from $100 to
    $200?** (`IN`, `BETWEEN` — both ends included)
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT product_id, product_name, category_id, price
        FROM products
        WHERE category_id IN (1, 5)
          AND price BETWEEN 100 AND 200
        ORDER BY price, product_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **`AND` is evaluated before `OR`.** We want "Electronics or Sports products that
    cost more than $300". Without parentheses, SQL reads
    `category_id = 1 OR (category_id = 5 AND price > 300)`: **every** Electronics
    product passes, cheap or not. Count both versions:
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT
            COUNT(*) FILTER (WHERE category_id = 1 OR category_id = 5 AND price > 300)
                AS without_parentheses,
            COUNT(*) FILTER (WHERE (category_id = 1 OR category_id = 5) AND price > 300)
                AS with_parentheses
        FROM products
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Rule: when a `WHERE` mixes `AND` and `OR`, **always add parentheses**. (Or use
    `category_id IN (1, 5) AND price > 300`.)

    **`LIKE`: which products have "Pro" in their name?** `%` = any text (also none),
    `_` = exactly one character. `LIKE` is case-sensitive; `ILIKE` is not.
    Look closely: "Protein Bars" matches too, because `'%Pro%'` only asks for the
    three letters `Pro` somewhere in the name.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT product_id, product_name
        FROM products
        WHERE product_name LIKE '%Pro%'
        ORDER BY product_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **`CASE`: put every product into a price band, and count the products per band.**
    `CASE` checks the `WHEN` lines from top to bottom and stops at the first one that
    is true, so each line only needs an upper limit.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT
            CASE
                WHEN price < 25  THEN '1. under $25'
                WHEN price < 100 THEN '2. $25 to $99.99'
                WHEN price < 250 THEN '3. $100 to $249.99'
                ELSE                  '4. $250 and more'
            END AS price_band,
            COUNT(*) AS num_products
        FROM products
        GROUP BY price_band
        ORDER BY price_band
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **String and date functions: a customer directory.** `||` glues text together,
    `UPPER()` changes case, `YEAR()` takes the year out of a date. (The first 5
    customers who joined in 2024.)
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT customer_id,
               first_name || ' ' || last_name AS full_name,
               UPPER(city) || ', ' || state   AS location,
               YEAR(join_date)                AS join_year
        FROM customers
        WHERE YEAR(join_date) = 2024
        ORDER BY join_date, customer_id
        LIMIT 5
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **`NULL` = "unknown / missing".** A shipment that has not arrived yet has no
    `delivery_date`. **How many shipments are not delivered yet?**

    `= NULL` never matches anything (the comparison is itself unknown) — always write
    `IS NULL`.
    """)
    return


app._unparsable_cell(
    """
    -- This query looks at a table called shipping and counts 
    -- rows in three different ways to demonstrate how SQL handles 
    -- missing (NULL) values:
    -- 1. with_is_null: Counts every shipment where the 
    --    delivery_date is missing (blank/unknown). This is the 
    --    correct way to check for missing data in SQL.
    -- 2. with_equals_null: Tries to count shipments where delivery_date 
    --    equals NULL. This will always return 0, because in SQL, NULL 
    --    represents an \"unknown\" value—nothing can ever be \"equal to\" 
    --    unknown (not even another NULL).
    -- 3. all_shipments: Counts the total number of rows (shipments) in 
    --    the entire table, regardless of whether they have a delivery 
    --    date or not.In short, it compares the right way (IS NULL) and 
    --    the wrong way (= NULL) to count undelivered shipments alongside 
    --    the total shipment count, using DuckDB's FILTER clause to do all 
    --     three counts in a single pass.
    sql(\"\"\"
        SELECT
            COUNT(*) FILTER (WHERE delivery_date IS NULL) AS with_is_null,
            COUNT(*) FILTER (WHERE delivery_date = NULL)  AS with_equals_null,
            COUNT(*)                                      AS all_shipments
        FROM shipping
    \"\"\")
    """,
    name="_"
)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **`COALESCE(a, b)` returns the first value that is not `NULL`.** Use it to show a
    friendly text instead of an empty cell. (Shipments 15 to 20; the date is
    turned into text first, so both values have the same type.)
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT shipping_id, order_id, carrier, ship_date,
               COALESCE(CAST(delivery_date AS VARCHAR), 'not delivered yet') AS delivered_on
        FROM shipping
        WHERE shipping_id BETWEEN 15 AND 20
        ORDER BY shipping_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **An `ENUM` type lists the only allowed values.** An order's status can only be one
    of four words; a typo like `'shiped'` is rejected.
    """)
    return


@app.cell
def _(con, run):
    con.execute("DROP TABLE IF EXISTS status_demo")   # so the cell can run again
    con.execute("DROP TYPE IF EXISTS order_status")
    run([
        "CREATE TYPE order_status AS ENUM ('processing', 'shipped', 'completed', 'cancelled')",
        "CREATE TABLE status_demo (order_id INTEGER PRIMARY KEY, status order_status NOT NULL)",
        "INSERT INTO status_demo VALUES (1, 'shipped')",
        "INSERT INTO status_demo VALUES (2, 'shiped')",
        "SELECT order_id, status FROM status_demo",
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **CRUD with a sequence (auto-increment).** A new table `wishlist` gets its
    `wish_id` from a **sequence**: `nextval('wish_seq')` gives 1, 2, 3, … Then
    **C**reate (`INSERT`), **R**ead (`SELECT`), **U**pdate, **D**elete.
    """)
    return


@app.cell
def _(con, run):
    con.execute("DROP TABLE IF EXISTS wishlist")      # so the cell can run again
    con.execute("DROP SEQUENCE IF EXISTS wish_seq")
    run([
        "CREATE SEQUENCE wish_seq START 1",
        """CREATE TABLE wishlist (
               wish_id     INTEGER DEFAULT nextval('wish_seq') PRIMARY KEY,
               customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
               product_id  INTEGER NOT NULL REFERENCES products(product_id),
               quantity    INTEGER NOT NULL CHECK (quantity > 0))""",
        "INSERT INTO wishlist (customer_id, product_id, quantity) VALUES (5, 1, 1), (5, 10, 2), (7, 3, 1)",
        "SELECT wish_id, customer_id, product_id, quantity FROM wishlist ORDER BY wish_id",
        "UPDATE wishlist SET quantity = 3 WHERE wish_id = 2",
        "DELETE FROM wishlist WHERE customer_id = 7",
        "SELECT wish_id, customer_id, product_id, quantity FROM wishlist ORDER BY wish_id",
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Week 4: Aggregation

    **Summarize the product catalog in one row:** number of products, lowest, highest
    and average price, and the total number of items in stock.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT
            COUNT(*)              AS num_products,
            MIN(price)            AS lowest_price,
            MAX(price)            AS highest_price,
            ROUND(AVG(price), 2)  AS average_price,
            CAST(SUM(stock_quantity) AS INTEGER) AS items_in_stock
        FROM products
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Three kinds of `COUNT`, on the `shipping` table:**

    - `COUNT(*)` counts **rows**;
    - `COUNT(column)` counts the values that are **not `NULL`**;
    - `COUNT(DISTINCT column)` counts the **different** values.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT
            COUNT(*)                AS all_shipments,
            COUNT(delivery_date)    AS delivered_shipments,
            COUNT(DISTINCT carrier) AS different_carriers
        FROM shipping
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **How many orders are in each status?** (`GROUP BY`: one row per group)
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT status, COUNT(*) AS num_orders
        FROM orders
        GROUP BY status
        ORDER BY num_orders DESC, status
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Which products have at least 5 reviews, and what is their average rating?**
    `WHERE` filters rows **before** grouping; `HAVING` filters **groups** after.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT product_id,
               COUNT(*)              AS num_reviews,
               ROUND(AVG(rating), 2) AS average_rating
        FROM reviews
        GROUP BY product_id
        HAVING COUNT(*) >= 5
        ORDER BY num_reviews DESC, product_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **`WHERE` and `HAVING` in one query: which customers have at least 5
    *completed* orders?** `WHERE` first throws away the orders that are not
    completed (a **row** condition); then `GROUP BY` makes one group per customer;
    then `HAVING` keeps the groups with 5 or more (a **group** condition).
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT customer_id, COUNT(*) AS completed_orders
        FROM orders
        WHERE status = 'completed'
        GROUP BY customer_id
        HAVING COUNT(*) >= 5
        ORDER BY completed_orders DESC, customer_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **How many orders were placed in each month of 2024?** (a Marimo chart from a
    `GROUP BY` result)
    """)
    return


@app.cell
def _(plt, sql):
    _monthly = sql("""
        SELECT MONTH(order_date) AS month, COUNT(*) AS num_orders
        FROM orders
        WHERE order_date >= DATE '2024-01-01' AND order_date < DATE '2025-01-01'
        GROUP BY month
        ORDER BY month
    """)
    _fig, _ax = plt.subplots(figsize=(8, 3))
    _ax.bar(_monthly["month"], _monthly["num_orders"], color="#4C72B0")
    _ax.set_xticks(range(1, 13))
    _ax.set_xlabel("month of 2024")
    _ax.set_ylabel("orders")
    _ax.set_title("Orders per month, 2024")
    _fig.tight_layout()
    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### How a `SELECT` query is executed: the logical order

    You **write** the clauses in one order, but the engine **reads** them in another.
    The numbers show that order for the review query above:

    ```sql
    SELECT   product_id, COUNT(*) AS num_reviews,          -- 5
             ROUND(AVG(rating), 2) AS average_rating
    FROM     reviews                                       -- 1
    WHERE    ...                                           -- 2 (this query has none)
    GROUP BY product_id                                    -- 3
    HAVING   COUNT(*) >= 5                                 -- 4
    ORDER BY num_reviews DESC, product_id                  -- 6
    LIMIT    ...;                                          -- 7 (this query has none)
    ```

    | Step | Clause | What it does |
    |:---:|---|---|
    | 1 | `FROM` / `JOIN` | find the rows and combine the tables |
    | 2 | `WHERE` | keep only the rows you want (**one row at a time**) |
    | 3 | `GROUP BY` | put the rows into groups; compute `COUNT`, `SUM`, `AVG`, … |
    | 4 | `HAVING` | keep only the groups you want (**one group at a time**) |
    | 5 | `SELECT` | pick and name the output columns (aliases are born here) |
    | 6 | `ORDER BY` | sort the result |
    | 7 | `LIMIT` | keep the first *n* rows |

    Short version: **F**ROM → **W**HERE → **G**ROUP BY → **H**AVING → **S**ELECT → **O**RDER BY → **L**IMIT.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### What the logical order explains

    - **No aggregate in `WHERE`.** `WHERE COUNT(*) >= 5` fails: `WHERE` (step 2) runs before the
      groups exist (step 3). Rule of thumb: **row condition → `WHERE`; group condition → `HAVING`.**
    - **Every `SELECT` column is grouped or aggregated.** After step 3 there is one row per
      `product_id`, so a column such as `customer_id` (many values per product) causes an error.
      Add it to `GROUP BY`, or aggregate it.
    - **`ORDER BY` can use an alias** (`ORDER BY num_reviews`): it runs after `SELECT`, so the
      name already exists.
    - **An alias in `WHERE`** should not work, since step 2 runs before step 5. DuckDB accepts it
      as a convenience, but PostgreSQL, MySQL and SQL Server reject it: repeat the expression instead.

    **Logical order ≠ what the engine really does.** The logical order defines **what** the answer
    is. The **optimizer** may do the work in a faster order that gives the same answer, for example
    applying `WHERE` while it reads the table. `EXPLAIN <query>` shows that plan without running
    the query; `EXPLAIN ANALYZE <query>` runs it and shows the real row counts and times.

    More in Week 4: `../week04-sql-aggregation/notebook_04_how_sql_executes_select.py`
    (every step run on a small table).

    **See the first two rules break.** Both queries below are wrong on purpose; read
    DuckDB's error messages (❌).
    """)
    return


@app.cell
def _(run):
    run([
        # an aggregate in WHERE: the groups do not exist yet at step 2
        "SELECT product_id, COUNT(*) FROM reviews WHERE COUNT(*) >= 5 GROUP BY product_id",
        # customer_id is neither grouped nor aggregated
        "SELECT product_id, customer_id, COUNT(*) FROM reviews GROUP BY product_id",
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Week 5: Joins

    ### The 3 joins side by side

    First on the **small** Week 5 example, so you can see every row. 4 departments
    and 6 employees. Two employees (Diana, Jane) have **no department** (`NULL`), and
    two departments (Sales, Finance) have **no employees**.
    """)
    return


@app.cell
def _(mo, toy_sql):
    mo.hstack(
        [
            mo.vstack([mo.md("**employees**"), toy_sql("SELECT * FROM employees ORDER BY emp_id")]),
            mo.vstack([mo.md("**departments**"), toy_sql("SELECT * FROM departments ORDER BY dept_id")]),
        ],
        justify="start",
        gap=2,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Same `ON` condition, three join types. `employees` is the **left** table (it is
    written first), `departments` the **right** one.

    | Join | Keeps … |
    |---|---|
    | `INNER JOIN` | only the rows that **match** on both sides |
    | `LEFT JOIN` | **every left row** (employees); no match → `NULL`s on the right |
    | `RIGHT JOIN` | **every right row** (departments); no match → `NULL`s on the left |
    """)
    return


@app.cell
def _(mo, toy_sql):
    _joins = {}
    for _join in ["INNER JOIN", "LEFT JOIN", "RIGHT JOIN"]:
        _joins[_join] = toy_sql(f"""
            SELECT e.emp_name, e.dept_id AS e_dept_id, d.dept_id AS d_dept_id, d.dept_name
            FROM employees AS e
            {_join} departments AS d ON d.dept_id = e.dept_id
            ORDER BY e.emp_id NULLS LAST, d.dept_id
        """)
    mo.hstack(
        [mo.vstack([mo.md(f"**{_name}** ({len(_df)} rows)"), _df]) for _name, _df in _joins.items()],
        justify="start",
        gap=1,
        wrap=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - `INNER`: Diana and Jane disappear (no department), and so do Sales and Finance (no employees).
    - `LEFT`: all 6 employees; Diana and Jane get `NULL` department columns.
    - `RIGHT`: all 4 departments; Sales and Finance get `NULL` employee columns.
    - `A RIGHT JOIN B` gives the same rows as `B LEFT JOIN A`. Most people write `LEFT JOIN`.

    **How many employees does each department have, including 0?** Count a column
    from the **optional** side, not `*`: `COUNT(*)` counts the `NULL` row that the
    outer join adds for Sales and Finance, and gives them 1 instead of 0.
    """)
    return


@app.cell
def _(toy_sql):
    toy_sql("""
        SELECT d.dept_name,
               COUNT(*)        AS count_star_wrong,
               COUNT(e.emp_id) AS count_emp_id_right
        FROM departments AS d
        LEFT JOIN employees AS e ON e.dept_id = d.dept_id
        GROUP BY d.dept_id, d.dept_name
        ORDER BY d.dept_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Joins on ShopSmart

    **What did order 3 contain?** For each item: product name, quantity, unit price
    and line total (`quantity × unit_price`). (`INNER JOIN`: only matching rows)
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT oi.item_id, p.product_name, oi.quantity, oi.unit_price,
               oi.quantity * oi.unit_price AS line_total
        FROM order_items AS oi
        INNER JOIN products AS p ON p.product_id = oi.product_id
        WHERE oi.order_id = 3
        ORDER BY oi.item_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Which products have never been reviewed?** `LEFT JOIN` keeps **every** product;
    a product without a review gets `NULL` in the review columns — keep only those rows.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT p.product_id, p.product_name
        FROM products AS p
        LEFT JOIN reviews AS r ON r.product_id = p.product_id
        WHERE r.review_id IS NULL
        ORDER BY p.product_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **How many orders have no shipment yet, by order status?**
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT o.status, COUNT(*) AS orders_without_shipment
        FROM orders AS o
        LEFT JOIN shipping AS s ON s.order_id = o.order_id
        WHERE s.shipping_id IS NULL
        GROUP BY o.status
        ORDER BY o.status
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Only `cancelled` and `processing` orders lack a shipment — as expected.

    ---
    ## Week 6: Joins II

    **What is the revenue of each product category, highest first?** (3 tables:
    `order_items` → `products` → `categories`)
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT c.category_name,
               SUM(oi.quantity * oi.unit_price) AS revenue
        FROM order_items AS oi
        INNER JOIN products   AS p ON p.product_id  = oi.product_id
        INNER JOIN categories AS c ON c.category_id = p.category_id
        GROUP BY c.category_name
        ORDER BY revenue DESC
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **How many products does each category have?** `RIGHT JOIN` keeps every row of
    the **right** table (`categories`): a category with no products would still be
    listed, with 0. (Here every category has 8.) It is the same as swapping the tables
    and writing `LEFT JOIN`.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT c.category_id, c.category_name, COUNT(p.product_id) AS num_products
        FROM products AS p
        RIGHT JOIN categories AS c ON c.category_id = p.category_id
        GROUP BY c.category_id, c.category_name
        ORDER BY c.category_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **`ON` vs. `WHERE` in a `LEFT JOIN`: how many orders did each customer place in
    January 2025, 0 included?** Where you put the date condition changes the answer:

    - **in `ON`**: the condition decides which orders *match*; a customer with no
      January order still gets one row (with `NULL`s) → **every** customer is kept;
    - **in `WHERE`**: the filter runs *after* the join and throws away the `NULL`
      rows → the customers with 0 orders are gone: the `LEFT JOIN` became an `INNER JOIN`.
    """)
    return


@app.cell
def _(sql):
    sql("""
        WITH condition_in_on AS (
            SELECT c.customer_id, COUNT(o.order_id) AS jan_2025_orders
            FROM customers AS c
            LEFT JOIN orders AS o
                ON  o.customer_id = c.customer_id
                AND o.order_date >= DATE '2025-01-01'
                AND o.order_date <  DATE '2025-02-01'
            GROUP BY c.customer_id
        ),
        condition_in_where AS (
            SELECT c.customer_id, COUNT(o.order_id) AS jan_2025_orders
            FROM customers AS c
            LEFT JOIN orders AS o ON o.customer_id = c.customer_id
            WHERE o.order_date >= DATE '2025-01-01'
              AND o.order_date <  DATE '2025-02-01'
            GROUP BY c.customer_id
        )
        SELECT 'condition in ON' AS version,
               COUNT(*) AS customers_listed,
               COUNT(*) FILTER (WHERE jan_2025_orders = 0) AS customers_with_0_orders
        FROM condition_in_on
        UNION ALL
        SELECT 'condition in WHERE',
               COUNT(*),
               COUNT(*) FILTER (WHERE jan_2025_orders = 0)
        FROM condition_in_where
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Self-join: which pairs of customers live in Denver?** The table is joined to
    **itself** (aliases `a` and `b`); `a.customer_id < b.customer_id` lists each pair
    once and never pairs a customer with themself.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT a.first_name || ' ' || a.last_name AS customer_1,
               b.first_name || ' ' || b.last_name AS customer_2
        FROM customers AS a
        INNER JOIN customers AS b
            ON a.city = b.city AND a.customer_id < b.customer_id
        WHERE a.city = 'Denver'
        ORDER BY a.customer_id, b.customer_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Week 7: Subqueries

    **Scalar subquery (one value): how many products cost more than the average
    product price?**
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT
            (SELECT ROUND(AVG(price), 2) FROM products) AS average_price,
            COUNT(*) AS products_above_average
        FROM products
        WHERE price > (SELECT AVG(price) FROM products)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **`IN` (a list): which customers have written at least one 1-star review?**
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT customer_id, first_name, last_name
        FROM customers
        WHERE customer_id IN (SELECT customer_id FROM reviews WHERE rating = 1)
        ORDER BY customer_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **The `NOT IN` trap.** If the list contains a `NULL`, `NOT IN` is never true: is 3
    different from an **unknown** value? Unknown. `NOT EXISTS` does not have this
    problem.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT
            3 NOT IN (1, 2)       AS list_without_null,
            3 NOT IN (1, 2, NULL) AS list_with_null
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **The trap on real tables: which departments have no employees?** (the small
    Week 5 database) The answer is Sales and Finance. But `employees.dept_id`
    contains `NULL` (Diana, Jane), so the `NOT IN` version returns **nothing**, with
    no error. `NOT EXISTS` and the `LEFT JOIN … IS NULL` anti-join both get it right.
    """)
    return


@app.cell
def _(mo, toy_sql):
    _versions = {
        "NOT IN (wrong: 0 rows)": """
            SELECT dept_name FROM departments
            WHERE dept_id NOT IN (SELECT dept_id FROM employees)
            ORDER BY dept_id""",
        "NOT EXISTS": """
            SELECT d.dept_name FROM departments AS d
            WHERE NOT EXISTS (SELECT 1 FROM employees AS e WHERE e.dept_id = d.dept_id)
            ORDER BY d.dept_id""",
        "LEFT JOIN … IS NULL": """
            SELECT d.dept_name FROM departments AS d
            LEFT JOIN employees AS e ON e.dept_id = d.dept_id
            WHERE e.emp_id IS NULL
            ORDER BY d.dept_id""",
    }
    mo.hstack(
        [mo.vstack([mo.md(f"**{_name}**"), mo.md(f"```sql\n{_q.strip()}\n```"), toy_sql(_q)])
         for _name, _q in _versions.items()],
        justify="start",
        gap=1,
        wrap=True,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **`EXISTS`: which customers placed at least one order in January 2025?**
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT c.customer_id, c.first_name, c.last_name
        FROM customers AS c
        WHERE EXISTS (
            SELECT 1
            FROM orders AS o
            WHERE o.customer_id = c.customer_id
              AND o.order_date >= DATE '2025-01-01'
              AND o.order_date <  DATE '2025-02-01'
        )
        ORDER BY c.customer_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Correlated subquery: which products cost more than the average price of their
    own category?** The inner query runs once for each product `p`, using `p.category_id`.
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT p.product_id, p.product_name, p.category_id, p.price
        FROM products AS p
        WHERE p.price > (
            SELECT AVG(p2.price)
            FROM products AS p2
            WHERE p2.category_id = p.category_id
        )
        ORDER BY p.category_id, p.price DESC, p.product_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **A derived table (a subquery in `FROM`): how many items does an order hold, on
    average?** The inner query makes one row per order with its number of items; the
    outer query then aggregates **those** rows. (An aggregate of an aggregate needs
    two steps: `AVG(SUM(...))` is not allowed.) A derived table must have a name
    (`AS per_order`).
    """)
    return


@app.cell
def _(sql):
    sql("""
        SELECT COUNT(*)               AS num_orders,
               ROUND(AVG(items), 2)   AS average_items,
               MIN(items)             AS fewest_items,
               MAX(items)             AS most_items
        FROM (
            SELECT order_id, SUM(quantity) AS items
            FROM order_items
            GROUP BY order_id
        ) AS per_order
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **A CTE (a named subquery): which customers have a revenue above $5,000 — the sum
    of `quantity × unit_price` over all their orders?**
    """)
    return


@app.cell
def _(sql):
    sql("""
        WITH customer_revenue AS (
            SELECT o.customer_id,
                   SUM(oi.quantity * oi.unit_price) AS revenue
            FROM orders AS o
            INNER JOIN order_items AS oi ON oi.order_id = o.order_id
            GROUP BY o.customer_id
        )
        SELECT c.customer_id, c.first_name, c.last_name, cr.revenue
        FROM customer_revenue AS cr
        INNER JOIN customers AS c ON c.customer_id = cr.customer_id
        WHERE cr.revenue > 5000
        ORDER BY cr.revenue DESC
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Week 8: Database design and normalization

    **1NF: one value per cell.** Someone sends us orders with **several products in one
    cell**. `string_split()` turns the text into a list, and `unnest()` gives each list
    item its own row — now the table is in 1NF.
    """)
    return


@app.cell
def _(sql):
    sql("""
        WITH messy_orders(order_id, products) AS (
            VALUES (1001, 'Laptop, Mouse, Keyboard'),
                   (1002, 'Phone'),
                   (1003, 'Phone, Charger')
        )
        SELECT order_id,
               unnest(string_split(products, ', ')) AS product
        FROM messy_orders
        ORDER BY order_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Why not one big table?** Imagine one wide table with a row per order item and
    every fact repeated in it: the customer's city, the product's name, the category's
    name. **How often would the same facts be stored?**
    """)
    return


@app.cell
def _(sql):
    sql("""
        WITH wide AS (
            SELECT oi.order_id, oi.product_id, cu.city, p.product_name, c.category_name
            FROM order_items AS oi
            INNER JOIN orders     AS o  ON o.order_id     = oi.order_id
            INNER JOIN customers  AS cu ON cu.customer_id = o.customer_id
            INNER JOIN products   AS p  ON p.product_id   = oi.product_id
            INNER JOIN categories AS c  ON c.category_id  = p.category_id
        )
        SELECT
            COUNT(*)                                        AS rows_in_wide_table,
            COUNT(*) FILTER (WHERE city = 'Boston')         AS times_boston_is_stored,
            COUNT(*) FILTER (WHERE category_name = 'Books') AS times_books_is_stored,
            COUNT(DISTINCT category_name)                   AS different_category_names
        FROM wide
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Renaming the category "Books" would mean updating every one of those rows — and
    missing one leaves the data contradicting itself (an **update anomaly**).

    **2NF and 3NF: find the dependencies with `GROUP BY … HAVING`.** In the wide table
    the key is `(order_id, product_id)`.

    - `product_name` depends on **only part** of the key (`product_id`) → a **partial
      dependency** → 2NF moves it to `products`.
    - `category_name` depends on `category_id`, which is **not** a key → a
      **transitive dependency** → 3NF moves it to `categories`.

    **Does `product_id` determine `product_name`, and `category_id` determine
    `category_name`?** If a value of the left column ever had two different values on
    the right, the query would list it. Both return 0 rows: the dependencies hold.
    """)
    return


@app.cell
def _(sql):
    sql("""
        WITH wide AS (
            SELECT oi.order_id, oi.product_id, p.product_name, p.category_id, c.category_name
            FROM order_items AS oi
            INNER JOIN products   AS p ON p.product_id  = oi.product_id
            INNER JOIN categories AS c ON c.category_id = p.category_id
        )
        SELECT 'product_id → product_name' AS dependency, product_id AS left_value
        FROM wide GROUP BY product_id HAVING COUNT(DISTINCT product_name) > 1
        UNION ALL
        SELECT 'category_id → category_name', category_id
        FROM wide GROUP BY category_id HAVING COUNT(DISTINCT category_name) > 1
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ShopSmart's 9 tables are already in 3NF: each fact is stored **once**, and the
    joins of Weeks 5–6 put it back together when a question needs it.

    ---
    ## Week 9: Ranking functions

    **Rank the products by number of reviews — `ROW_NUMBER`, `RANK` and `DENSE_RANK`
    side by side (the 10 most-reviewed products; ties in `ROW_NUMBER` broken by
    `product_id`).** Watch how each function treats **ties**.
    """)
    return


@app.cell
def _(sql):
    sql("""
        WITH review_counts AS (
            SELECT product_id, COUNT(*) AS num_reviews
            FROM reviews
            GROUP BY product_id
        )
        SELECT product_id, num_reviews,
               ROW_NUMBER() OVER (ORDER BY num_reviews DESC, product_id) AS row_number,
               RANK()       OVER (ORDER BY num_reviews DESC)             AS rank,
               DENSE_RANK() OVER (ORDER BY num_reviews DESC)             AS dense_rank
        FROM review_counts
        ORDER BY num_reviews DESC, product_id
        LIMIT 10
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    | Function | Ties get … | After a tie of 3 at the top, the next value is … |
    |---|---|---|
    | `ROW_NUMBER()` | **different** numbers (1, 2, 3) | 4 |
    | `RANK()` | the **same** number (1, 1, 1) | 4 (it skips 2 and 3) |
    | `DENSE_RANK()` | the **same** number (1, 1, 1) | 2 (no gaps) |

    **Which products have the 2nd-highest number of reviews?** "2nd-highest *value*"
    needs `DENSE_RANK() = 2`. With `RANK()`, no row has rank 2 here (it jumps from 1
    to 4), so `RANK() = 2` returns nothing.
    """)
    return


@app.cell
def _(sql):
    sql("""
        WITH review_counts AS (
            SELECT product_id, COUNT(*) AS num_reviews
            FROM reviews
            GROUP BY product_id
        ),
        ranked AS (
            SELECT product_id, num_reviews,
                   RANK()       OVER (ORDER BY num_reviews DESC) AS rnk,
                   DENSE_RANK() OVER (ORDER BY num_reviews DESC) AS dense_rnk
            FROM review_counts
        )
        SELECT 'DENSE_RANK() = 2' AS version, product_id, num_reviews
        FROM ranked WHERE dense_rnk = 2
        UNION ALL
        SELECT 'RANK() = 2', product_id, num_reviews
        FROM ranked WHERE rnk = 2
        ORDER BY version, product_id
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Ranking vs. `LIMIT`: which products are in the top 4 by number of reviews?**
    `LIMIT 4` cuts after 4 rows, even in the middle of a tie: two products have 5
    reviews, but only one fits, and which one is an accident of sorting. `RANK() <= 4`
    keeps **every** product that ties. Rule: **"top N" with possible ties → use a
    ranking function, not `LIMIT`.**
    """)
    return


@app.cell
def _(mo, sql):
    _with_limit = sql("""
        SELECT product_id, COUNT(*) AS num_reviews
        FROM reviews
        GROUP BY product_id
        ORDER BY num_reviews DESC
        LIMIT 4
    """)
    _with_rank = sql("""
        WITH ranked AS (
            SELECT product_id, COUNT(*) AS num_reviews,
                   RANK() OVER (ORDER BY COUNT(*) DESC) AS rnk
            FROM reviews
            GROUP BY product_id
        )
        SELECT product_id, num_reviews, rnk
        FROM ranked
        WHERE rnk <= 4
        ORDER BY rnk, product_id
    """)
    mo.hstack(
        [
            mo.vstack([mo.md(f"**`LIMIT 4`** ({len(_with_limit)} rows)"), _with_limit]),
            mo.vstack([mo.md(f"**`RANK() <= 4`** ({len(_with_rank)} rows)"), _with_rank]),
        ],
        justify="start",
        gap=2,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Top N per group, live.** Pick a category and N: the query below finds the N
    products with the most revenue **in that category** (`RANK()` with
    `PARTITION BY` inside a CTE, then `WHERE rnk <= N` outside — `WHERE` cannot see a
    rank computed in the same query). With `RANK()`, a tie can return more than N rows.
    """)
    return


@app.cell
def _(mo, sql):
    _names = sql("SELECT category_name FROM categories ORDER BY category_id")["category_name"].tolist()
    category = mo.ui.dropdown(options=_names, value="Electronics", label="Category")
    top_n = mo.ui.slider(start=1, stop=8, value=3, label="N")
    mo.hstack([category, top_n], justify="start", gap=2)
    return category, top_n


@app.cell
def _(category, sql, top_n):
    sql("""
        WITH product_revenue AS (
            SELECT c.category_name, p.product_name,
                   SUM(oi.quantity * oi.unit_price) AS revenue
            FROM order_items AS oi
            INNER JOIN products   AS p ON p.product_id  = oi.product_id
            INNER JOIN categories AS c ON c.category_id = p.category_id
            GROUP BY c.category_name, p.product_name
        ),
        ranked AS (
            SELECT *, RANK() OVER (PARTITION BY category_name ORDER BY revenue DESC) AS rnk
            FROM product_revenue
        )
        SELECT rnk, product_name, revenue
        FROM ranked
        WHERE category_name = ? AND rnk <= ?
        ORDER BY rnk, product_name
    """, [category.value, top_n.value])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Exactly one row per group: who is the best customer (highest revenue) in each
    state?** `ROW_NUMBER()` never gives two rows the same number, so `rn = 1` keeps
    exactly one customer per state. (If two customers could tie and you want both,
    use `RANK()` instead.) Three steps: revenue per customer → number the customers
    inside each state → keep number 1.
    """)
    return


@app.cell
def _(sql):
    sql("""
        WITH customer_revenue AS (
            SELECT c.state, c.customer_id, c.first_name, c.last_name,
                   SUM(oi.quantity * oi.unit_price) AS revenue
            FROM customers AS c
            INNER JOIN orders      AS o  ON o.customer_id = c.customer_id
            INNER JOIN order_items AS oi ON oi.order_id   = o.order_id
            GROUP BY c.state, c.customer_id, c.first_name, c.last_name
        ),
        numbered AS (
            SELECT *,
                   ROW_NUMBER() OVER (PARTITION BY state ORDER BY revenue DESC) AS rn
            FROM customer_revenue
        )
        SELECT state, customer_id, first_name, last_name, revenue
        FROM numbered
        WHERE rn = 1
        ORDER BY state
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Week 10: Transactions

    A **transaction** makes several changes **all or nothing**. Below, two orders
    lower the stock of product 1 (12 in stock) on a **copy** of the table:

    1. sell 2 → `COMMIT` → the stock is 10;
    2. sell 2 **and** 20 in one transaction → the second `UPDATE` breaks
       `CHECK (stock_quantity >= 0)` → the transaction is aborted → `ROLLBACK` →
       the stock is still 10: the first −2 of that transaction was undone too.
    """)
    return


@app.cell
def _(con, run):
    con.execute("DROP TABLE IF EXISTS stock_demo")    # so the cell can run again
    run([
        """CREATE TABLE stock_demo (
               product_id     INTEGER PRIMARY KEY,
               stock_quantity INTEGER NOT NULL CHECK (stock_quantity >= 0))""",
        "INSERT INTO stock_demo SELECT product_id, stock_quantity FROM products",
        "BEGIN",
        "UPDATE stock_demo SET stock_quantity = stock_quantity - 2 WHERE product_id = 1",
        "COMMIT",
        "SELECT stock_quantity FROM stock_demo WHERE product_id = 1",
        "BEGIN",
        "UPDATE stock_demo SET stock_quantity = stock_quantity - 2 WHERE product_id = 1",
        "UPDATE stock_demo SET stock_quantity = stock_quantity - 20 WHERE product_id = 1",
        "ROLLBACK",
        "SELECT stock_quantity FROM stock_demo WHERE product_id = 1",
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **ACID in one table:**

    | Letter | Means | In the example above |
    |---|---|---|
    | **A**tomicity | all or nothing | the −2 and the −20 were undone together |
    | **C**onsistency | the rules (keys, `CHECK`, `NOT NULL`) always hold | the stock never went below 0 |
    | **I**solation | users running at the same time do not see each other's half-done work | see `notebook_transactions_demo_2.py` |
    | **D**urability | after `COMMIT`, the change survives a crash | the first −2 stays saved |

    More in Week 10: `../week10-transactions-acid/notebook_transactions_demo_1.py`
    (ACID on a bank table) and `../week10-transactions-acid/notebook_transactions_demo_2.py`
    (orders, returns, two users at once).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## The 10 Most Common Mistakes

    | # | Mistake | Fix | See |
    |:---:|---|---|---|
    | 1 | `WHERE x = NULL` | `WHERE x IS NULL` | Week 3 |
    | 2 | `AND` and `OR` mixed without parentheses | add parentheses (or use `IN`) | Week 3 |
    | 3 | an aggregate in `WHERE` (`WHERE COUNT(*) > 5`) | put group conditions in `HAVING` | Week 4 |
    | 4 | a `SELECT` column that is neither grouped nor aggregated | add it to `GROUP BY`, or aggregate it | Week 4 |
    | 5 | `COUNT(*)` after a `LEFT JOIN` gives 1 instead of 0 | count a column of the optional table | Week 5 |
    | 6 | a filter on the right table in `WHERE` turns a `LEFT JOIN` into an `INNER JOIN` | move that condition into `ON` | Week 6 |
    | 7 | a join without an `ON` condition, or with the wrong columns | join a foreign key to its primary key | Weeks 5–6 |
    | 8 | `NOT IN` on a list that can contain `NULL` → 0 rows | `NOT EXISTS`, or `LEFT JOIN … IS NULL` | Week 7 |
    | 9 | `WHERE rnk <= 3` in the same query that computes `rnk` | compute the rank in a CTE, filter outside | Week 9 |
    | 10 | `LIMIT n` for "top n" when values can tie | `RANK()` / `DENSE_RANK()` `<= n` | Week 9 |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Practice Questions

    Write each query yourself first (in a new cell: `sql(''' your query ''')`), then open
    the answer to compare. Many different queries can be correct: compare the
    **result**, not the wording.
    """)
    return


@app.cell
def _(mo, sql):
    _practice = [
        ("P1 (Week 3) · Which customers joined in 2024 and live in California or Oregon? Oldest join date first.",
         """SELECT customer_id, first_name, last_name, state, join_date
    FROM customers
    WHERE YEAR(join_date) = 2024
      AND state IN ('CA', 'OR')
    ORDER BY join_date, customer_id"""),
        ("P2 (Week 4) · For each carrier: number of shipments, average shipping cost, and number delivered. Only carriers whose average cost is above $14.",
         """SELECT carrier,
           COUNT(*)                     AS num_shipments,
           ROUND(AVG(shipping_cost), 2) AS average_cost,
           COUNT(delivery_date)         AS num_delivered
    FROM shipping
    GROUP BY carrier
    HAVING AVG(shipping_cost) > 14
    ORDER BY average_cost DESC"""),
        ("P3 (Weeks 4–6) · Number of reviews and average rating per category name. Only categories whose average rating is below 4.",
         """SELECT c.category_name,
           COUNT(*)                AS num_reviews,
           ROUND(AVG(r.rating), 2) AS average_rating
    FROM reviews AS r
    INNER JOIN products   AS p ON p.product_id  = r.product_id
    INNER JOIN categories AS c ON c.category_id = p.category_id
    GROUP BY c.category_name
    HAVING AVG(r.rating) < 4
    ORDER BY average_rating, c.category_name"""),
        ("P4 (Week 6) · How many 1-star reviews does each category have? Show every category, 0 included.",
         """SELECT c.category_name, COUNT(r.review_id) AS one_star_reviews
    FROM categories AS c
    LEFT JOIN products AS p ON p.category_id = c.category_id
    LEFT JOIN reviews  AS r ON r.product_id  = p.product_id
                           AND r.rating = 1        -- in ON, not in WHERE
    GROUP BY c.category_name
    ORDER BY one_star_reviews, c.category_name"""),
        ("P5 (Week 7) · How many customers have never written a 5-star review?",
         """SELECT COUNT(*) AS customers_without_5_star_review
    FROM customers AS c
    WHERE NOT EXISTS (
        SELECT 1
        FROM reviews AS r
        WHERE r.customer_id = c.customer_id
          AND r.rating = 5
    )"""),
        ("P6 (Week 7) · How many orders hold more items (sum of quantity) than the average order?",
         """WITH per_order AS (
        SELECT order_id, SUM(quantity) AS items
        FROM order_items
        GROUP BY order_id
    )
    SELECT COUNT(*) AS orders_above_average
    FROM per_order
    WHERE items > (SELECT AVG(items) FROM per_order)"""),
        ("P7 (Week 9) · Rank the states by number of customers, most first, with no gaps in the ranks.",
         """SELECT state,
           COUNT(*) AS num_customers,
           DENSE_RANK() OVER (ORDER BY COUNT(*) DESC) AS state_rank
    FROM customers
    GROUP BY state
    ORDER BY state_rank, state"""),
        ("P8 (Week 9) · For each category, the 2 most expensive products (ties included).",
         """WITH ranked AS (
        SELECT c.category_name, p.product_name, p.price,
               DENSE_RANK() OVER (PARTITION BY c.category_name
                                  ORDER BY p.price DESC) AS price_rank
        FROM products AS p
        INNER JOIN categories AS c ON c.category_id = p.category_id
    )
    SELECT category_name, price_rank, product_name, price
    FROM ranked
    WHERE price_rank <= 2
    ORDER BY category_name, price_rank, product_name"""),
    ]
    mo.accordion({
        _question: mo.vstack([mo.md(f"```sql\n{_query}\n```"), sql(_query)])
        for _question, _query in _practice
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "P9 (Week 10) · In the Week 10 example, the second transaction subtracted 2 and then 20. Why is the stock 10 at the end, and not 8?": mo.md(r"""
        Because of **atomicity**: a transaction is all or nothing. The `UPDATE` that
        subtracts 20 breaks `CHECK (stock_quantity >= 0)`, so the whole transaction
        fails and `ROLLBACK` undoes **every** change in it, including the −2 that
        worked. Only the first transaction (−2, then `COMMIT`) is saved: 12 − 2 = 10.
        """),
        "P10 (Week 8) · A table `order_lines(order_id, product_id, product_name, quantity)` has the key (order_id, product_id). Which normal form does it break, and how do you fix it?": mo.md(r"""
        **2NF.** `product_name` depends on only **part** of the key (`product_id`): a
        partial dependency. Fix: move `product_name` into a `products(product_id,
        product_name)` table and keep `order_lines(order_id, product_id, quantity)`;
        join them when you need the name.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Before the Final Exam: Checklist

    | Week | Can you … |
    |---|---|
    | 1 | explain what a database, a table, a row and a column are? |
    | 2 | name the primary key and the foreign keys of a table, and spot a 1:N vs. an M:N relationship? |
    | 3 | filter (`AND`/`OR` with parentheses, `IN`, `BETWEEN`, `LIKE`), sort and limit rows; use `CASE` and `COALESCE`; handle `NULL` with `IS NULL`; write `INSERT` / `UPDATE` / `DELETE`? |
    | 4 | use the 3 kinds of `COUNT`, aggregate with `GROUP BY`, know when to use `WHERE` vs. `HAVING`, and list the logical order of a `SELECT`? |
    | 5 | predict the rows of an `INNER`, `LEFT` and `RIGHT JOIN`, and find "rows without a match"? |
    | 6 | join 3+ tables, put a condition in `ON` vs. `WHERE`, and join a table to itself? |
    | 7 | write scalar, `IN`, `EXISTS` and correlated subqueries, a derived table and a CTE — and avoid the `NOT IN` trap? |
    | 8 | put a table into 1NF, 2NF and 3NF, and explain the update anomaly? |
    | 9 | choose between `ROW_NUMBER`, `RANK` and `DENSE_RANK`, find the top N per group, and say why `LIMIT` is not enough? |
    | 10 | explain ACID, and use `BEGIN` / `COMMIT` / `ROLLBACK`? |

    **Good luck on the final exam!**

    ---

    *OMIS 105 — Introduction to Database Management Systems — Fall 2026*
    """)
    return


if __name__ == "__main__":
    app.run()
