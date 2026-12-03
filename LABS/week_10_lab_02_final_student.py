import marimo

__generated_with = "0.23.10"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # OMIS 105 — Week 10: Final Lab
    ## Lab 2 — Aggregation, Joins & Ranking · Student
    ## Lab 2 — Aggregation, Joins & Ranking · Student

    This is the **last lab of the course**. It brings three big ideas
    together on one small **Campus Store** database:

    * **Part A — Aggregation:** `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`,
      `GROUP BY`, `HAVING`
    * **Part B — Joins:** `INNER JOIN` across 2, 3 and 4 tables,
      `LEFT JOIN` to find what is *missing*
    * **Part C — Ranking:** `ROW_NUMBER`, `RANK`, `DENSE_RANK`, with
      and without `PARTITION BY`

    **The database (4 tables)**

    | Table | Columns | Rows |
    |---|---|---|
    | `customers` | `customer_id`, `name`, `city` | 8 |
    | `products` | `product_id`, `product_name`, `category`, `price` | 10 |
    | `orders` | `order_id`, `customer_id`, `order_date` | 10 |
    | `order_items` | `order_id`, `product_id`, `qty` | 18 |

    `orders.customer_id` → `customers`, `order_items.order_id` → `orders`,
    `order_items.product_id` → `products`. One order line is worth
    `qty * price`.

    **Ranking reminder**

    | Function | Ties get… | Next number after a tie |
    |---|---|---|
    | `ROW_NUMBER()` | different numbers (1, 2) | continues (3) |
    | `RANK()` | the same number (1, 1) | **skips** (3) |
    | `DENSE_RANK()` | the same number (1, 1) | **no gap** (2) |

    Run the setup cells first, then write your SQL in each question cell (replace `-- YOUR SQL HERE`).

    Same pattern as every lab: predictions, a bug to find, an optional bonus.
    """)
    return


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    _customers = mo.sql(
        f"""
        CREATE OR REPLACE TABLE customers AS
        SELECT * FROM (
            VALUES
            (1, 'Ana Lopez',   'San Jose'),
            (2, 'Ben Carter',  'Santa Clara'),
            (3, 'Chloe Wong',  'San Jose'),
            (4, 'Diego Ramos', 'Palo Alto'),
            (5, 'Emma Davis',  'Santa Clara'),
            (6, 'Farah Khan',  'Palo Alto'),
            (7, 'Gabe Miller', 'San Jose'),
            (8, 'Hana Sato',   'Santa Clara')
        ) AS t(customer_id, name, city);
        """
    )
    return


@app.cell
def _(mo):
    _products = mo.sql(
        f"""
        CREATE OR REPLACE TABLE products AS
        SELECT * FROM (
            VALUES
            (1,  'SCU Hoodie',    'Apparel',     55.00),
            (2,  'SCU T-Shirt',   'Apparel',     25.00),
            (3,  'Bronco Cap',    'Apparel',     25.00),
            (4,  'Notebook Pack', 'Supplies',    12.00),
            (5,  'Pen Set',       'Supplies',     8.00),
            (6,  'Backpack',      'Supplies',    55.00),
            (7,  'Water Bottle',  'Accessories', 20.00),
            (8,  'Laptop Sleeve', 'Accessories', 35.00),
            (9,  'Phone Charger', 'Accessories', 30.00),
            (10, 'Desk Lamp',     'Accessories', 40.00)
        ) AS t(product_id, product_name, category, price);
        """
    )
    return


@app.cell
def _(mo):
    _orders = mo.sql(
        f"""
        CREATE OR REPLACE TABLE orders AS
        SELECT order_id, customer_id, CAST(order_date AS DATE) AS order_date
        FROM (
            VALUES
            (101, 1, '2026-09-05'),
            (102, 2, '2026-09-07'),
            (103, 3, '2026-09-12'),
            (104, 1, '2026-09-20'),
            (105, 4, '2026-10-02'),
            (106, 5, '2026-10-08'),
            (107, 6, '2026-10-15'),
            (108, 2, '2026-10-21'),
            (109, 3, '2026-11-03'),
            (110, 5, '2026-11-10')
        ) AS t(order_id, customer_id, order_date);
        """
    )
    return


@app.cell
def _(mo):
    _order_items = mo.sql(
        f"""
        CREATE OR REPLACE TABLE order_items AS
        SELECT * FROM (
            VALUES
            (101, 1, 1), (101, 5, 2),
            (102, 2, 2), (102, 7, 1),
            (103, 6, 1), (103, 4, 3),
            (104, 8, 1), (104, 3, 1),
            (105, 1, 2),
            (106, 9, 1), (106, 4, 2),
            (107, 2, 1), (107, 5, 1), (107, 7, 2),
            (108, 3, 1),
            (109, 7, 2),
            (110, 6, 1), (110, 5, 3)
        ) AS t(order_id, product_id, qty);
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Part A — Aggregation

    ### Q1. Product summary in one row

    Show the number of products, the cheapest price, the most expensive
    price, and the average price (rounded to 2 decimals). Name the
    columns `num_products`, `cheapest`, `most_expensive`, `avg_price`.
    """)
    return


@app.cell
def _(mo):
    q1 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q2. Products per category

    For each `category`, show the number of products and the average
    price (rounded to 2 decimals). Sort by average price, highest first.
    """)
    return


@app.cell
def _(mo):
    q2 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q3. Cities with at least 3 customers

    Count the customers in each `city`, and keep only the cities with
    **3 or more** customers.

    🔮 **Predict first:** there are 8 customers in 3 cities. Which city
    will be filtered out? Should the filter go in `WHERE` or in `HAVING`?
    """)
    return


@app.cell
def _(mo):
    q3 = mo.sql(
        f"""
        -- Predict: the city that drops out = ___
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Part B — Joins

    ### Q4. Orders with the customer's name

    Show every order: `order_id`, `order_date`, and the customer's
    `name` and `city`. Sort by `order_id`.
    """)
    return


@app.cell
def _(mo):
    q4 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q5. Every order line, with a line total

    Join **all four tables** to show `order_id`, customer `name`,
    `product_name`, `qty`, `price`, and `line_total = qty * price`.
    Sort by `order_id`, then `product_name`.

    🔮 **Predict first:** how many rows will you get: 10 (orders), 8
    (customers), or 18 (order lines)?
    """)
    return


@app.cell
def _(mo):
    q5 = mo.sql(
        f"""
        -- Predict: number of rows = ___
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q6. Customers who never ordered

    Use a `LEFT JOIN` to list the customers (`customer_id`, `name`,
    `city`) who have **no** orders.

    🔮 **Predict first:** how many customers are there, and how many
    distinct customers appear in `orders`? So how many rows do you expect?
    """)
    return


@app.cell
def _(mo):
    q6 = mo.sql(
        f"""
        -- Predict: number of rows = ___
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q7. 🐞 Debug it

    A classmate wants the **number of orders for every customer**,
    including customers with 0 orders:

    ```sql
    SELECT c.name, COUNT(*) AS num_orders
    FROM customers AS c
    LEFT JOIN orders AS o
           ON c.customer_id = o.customer_id
    GROUP BY c.name
    ORDER BY num_orders DESC, c.name;
    ```

    It runs with no error, but two numbers are wrong. Run it, find them,
    explain why, and write the fixed query.
    """)
    return


@app.cell
def _(mo):
    q7 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q8. Join + aggregation: revenue per customer

    For every customer who ordered, show `name`, the number of orders
    (`num_orders`) and the total `revenue` (sum of `qty * price`). Sort
    by revenue, highest first, then by name.

    ⚠️ Count orders with `COUNT(DISTINCT o.order_id)`. Why not just
    `COUNT(*)` here?
    """)
    return


@app.cell
def _(mo):
    q8 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Part C — Ranking

    ### Q9. Three ranking functions on price

    Show every product's `product_name` and `price`, plus `row_num`,
    `rnk` and `dense_rnk` from `ROW_NUMBER`, `RANK` and `DENSE_RANK`,
    all by price, highest first. For `ROW_NUMBER` break ties by
    `product_name`. Sort the result by `row_num`.

    🔮 **Predict first:** Backpack and SCU Hoodie both cost $55. What do
    they get from each function? What does **Desk Lamp** (next price,
    $40) get from each function?
    """)
    return


@app.cell
def _(mo):
    q9 = mo.sql(
        f"""
        -- Predict: Desk Lamp gets row_num ___, rnk ___, dense_rnk ___
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q10. Rank the customers by revenue

    Start from your Q8 query: put it in a CTE called `customer_revenue`
    (`name`, `revenue`). Then show `name`, `revenue`, `rnk` (`RANK`) and
    `dense_rnk` (`DENSE_RANK`) by revenue, highest first.

    ✍️ **Explain it:** Diego Ramos has the 3rd-highest revenue *amount*.
    Why is his `rnk` 4 but his `dense_rnk` 3?
    """)
    return


@app.cell
def _(mo):
    q10 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q11. Best-selling product in each category

    Find the product with the most **units sold** (`SUM(qty)`) in each
    `category`. Use `RANK() OVER (PARTITION BY category ORDER BY units
    DESC)` and keep rank 1. Show `category`, `product_name`, `units`.

    🔮 **Predict first:** in Apparel, SCU Hoodie and SCU T-Shirt both
    sold 3 units. How many rows will you get with `RANK`? And if you
    used `ROW_NUMBER` instead?
    """)
    return


@app.cell
def _(mo):
    q11 = mo.sql(
        f"""
        -- Predict: rows with RANK = ___, rows with ROW_NUMBER = ___
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q12. 🐞 Debug it

    A classmate wants the **top customer (by revenue) in each city**:

    ```sql
    WITH customer_revenue AS (
        SELECT c.city, c.name, SUM(oi.qty * p.price) AS revenue
        FROM customers AS c
        JOIN orders      AS o  ON c.customer_id = o.customer_id
        JOIN order_items AS oi ON o.order_id    = oi.order_id
        JOIN products    AS p  ON oi.product_id = p.product_id
        GROUP BY c.city, c.name
    )
    SELECT city, name, revenue
    FROM customer_revenue
    WHERE RANK() OVER (PARTITION BY city ORDER BY revenue DESC) = 1;
    ```

    Run it: it fails. Read the error message, explain it, and write the
    fixed query (sort by `city`, `name`).
    """)
    return


@app.cell
def _(mo):
    q12 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### 🌟 Q13. Bonus (optional): all three ideas in one query

    Rank the **categories** by total revenue with `DENSE_RANK` (highest
    = 1). Show `category`, `revenue`, `revenue_rank`.

    Hint: use `products LEFT JOIN order_items` so a product that never
    sold is still counted, and `COALESCE(SUM(...), 0)` so a category
    with no sales would show 0, not `NULL`. Which product never sold?
    """)
    return


@app.cell
def _(mo):
    q13 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## ✅ Exit Ticket — before you submit

    This was the last lab. Fill in the two lines below.
    """)
    return


@app.cell
def _():
    exit_ticket = """
    1. One thing that clicked for you in this course:


    2. One thing about joins or ranking that is still fuzzy or confusing:


    """
    return (exit_ticket,)


if __name__ == "__main__":
    app.run()
