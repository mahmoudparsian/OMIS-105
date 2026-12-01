import marimo

__generated_with = "0.24.2"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # OMIS 105 — Week 10: Transactions & ACID
    ## Lab 2 — Rollbacks, Constraints & Isolation · Student

    Work with a **Banking** database. Understand ACID properties — Atomicity, Consistency, Isolation, Durability — through SQL transactions, rollbacks, and constraint enforcement. Run the setup cells first, then write your SQL in each question cell (replace `-- YOUR SQL HERE`).

    ⚠️ **Note:** this version creates `accounts` with an actual
    `PRIMARY KEY` and `NOT NULL` constraint declared. Without them (the
    original setup), Q4 and Q5 below would test nothing — DuckDB
    wouldn't enforce anything, and a "duplicate ID" insert would just
    silently succeed.

    Q4 and Q5 are **supposed** to show a real error when you run them —
    that's the correct outcome, not something to fix.

    Same pattern otherwise: a prediction, a bug, an optional bonus.
    """)
    return


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    accounts = mo.sql(
        f"""
        CREATE OR REPLACE TABLE accounts (
          account_id   INTEGER PRIMARY KEY,
          owner        VARCHAR NOT NULL,
          balance      DECIMAL(10,2),
          account_type VARCHAR,
          opened_date  VARCHAR
        );
        INSERT INTO accounts VALUES
            (1001,'Alice Nguyen',  5000.00,'Checking','2020-01-15'),
            (1002,'Alice Nguyen',  12000.00,'Savings', '2020-01-15'),
            (1003,'Bob Patel',     3500.00,'Checking','2019-06-01'),
            (1004,'Bob Patel',     8000.00,'Savings', '2019-06-01'),
            (1005,'Carol Johnson', 9200.00,'Checking','2021-03-10'),
            (1006,'David Kim',     1500.00,'Checking','2022-11-05'),
            (1007,'Eva Martinez',  25000.00,'Savings','2018-04-20'),
            (1008,'Frank Lee',     400.00, 'Checking','2023-01-01');
        """
    )
    return


@app.cell
def _(mo):
    transactions = mo.sql(
        f"""
        CREATE OR REPLACE TABLE transactions AS
        SELECT * FROM (
            VALUES
            (1,1001,'Debit', 200.00,'2024-01-10 10:00','Grocery Store'),
            (2,1001,'Credit',1500.00,'2024-01-15 09:00','Payroll Deposit'),
            (3,1002,'Credit',500.00, '2024-01-20 11:00','Interest'),
            (4,1003,'Debit', 100.00,'2024-01-22 14:00','ATM Withdrawal'),
            (5,1004,'Debit', 2000.00,'2024-02-01 10:00','Rent Payment'),
            (6,1005,'Credit',3000.00,'2024-02-05 09:00','Freelance Payment'),
            (7,1006,'Debit', 500.00,'2024-02-10 15:00','Car Insurance'),
            (8,1007,'Credit',1000.00,'2024-02-15 11:00','Dividend'),
            (9,1001,'Debit', 350.00,'2024-03-01 13:00','Electricity Bill'),
            (10,1003,'Credit',800.00,'2024-03-05 09:00','Payroll Deposit'),
            (11,1005,'Debit',150.00, '2024-03-10 12:00','Online Shopping'),
            (12,1006,'Credit',2000.00,'2024-03-15 09:00','Salary')
        ) AS t(txn_id, account_id, txn_type, amount, txn_date, description);
        """
    )
    return


@app.cell
def _(mo):
    audit_log = mo.sql(
        f"""
        CREATE OR REPLACE TABLE audit_log AS
        SELECT * FROM (
            VALUES
            (1,'UPDATE','accounts',1001,'2024-01-15 09:00','system'),
            (2,'INSERT','transactions',2,'2024-01-15 09:00','system'),
            (3,'UPDATE','accounts',1006,'2024-03-15 09:00','system'),
            (4,'INSERT','transactions',12,'2024-03-15 09:00','system')
        ) AS t(log_id, action, table_name, record_id, changed_at, changed_by);
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q1. Demonstrate atomicity: begin a transfer, perform both UPDATE statements, then verify balances.

    ✍️ **Explain it:** why wrap the two `UPDATE`s in
    `BEGIN`...`COMMIT` at all? What could go wrong if the first
    `UPDATE` ran, then something failed (a crash, a network drop)
    *before* the second `UPDATE` ran — with no transaction wrapping
    them?
    """)
    return


@app.cell
def _(mo):
    q1 = mo.sql(
        f"""
        -- Explanation:
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q2. Demonstrate ROLLBACK: attempt a debit, then roll back — balance should be unchanged.

    🔮 **Predict first:** David's balance is currently `$1,500`.
    After `BEGIN`, subtracting `$9,999`, and then `ROLLBACK` — what
    do you expect his final balance to be?
    """)
    return


@app.cell
def _(mo):
    q2 = mo.sql(
        f"""
        -- Predict: final balance = ___
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q3. Add a CHECK constraint to prevent negative balances on a new table.
    """)
    return


@app.cell
def _(mo):
    q3 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q4. Try inserting a duplicate primary key and observe the error (Consistency).

    ⚠️ **This cell is supposed to fail.** `account_id` is declared
    `PRIMARY KEY` above, so inserting another row with `1001` should
    raise a real `Constraint Error`. Run it and read the error
    message — that error *is* the correct answer to this question.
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
    ### Q5. Add a NOT NULL constraint — create a table where `owner` cannot be NULL, then try to violate it.

    ⚠️ **This cell is also supposed to fail**, same idea as Q4 —
    this time on `owner`, which is declared `NOT NULL`.
    """)
    return


@app.cell
def _(mo):
    q5 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q6. Show the net balance for all accounts by joining `accounts` with aggregated `transactions`.
    """)
    return


@app.cell
def _(mo):
    q6 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q7. Simulate a failed transfer (balance would go negative) and ROLLBACK.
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
    ### Q8. Insert an audit log entry for a manual correction action.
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
    ### Q9. Show accounts that have had more than 2 transactions (high activity).
    """)
    return


@app.cell
def _(mo):
    q9 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q10. Demonstrate durability concept: INSERT a record, commit, then SELECT to confirm it persists.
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
    ### Q11. 🐞 Debug it

    A classmate wanted to try a risky update safely, so they could
    undo it if needed, and wrote:

    ```sql
    UPDATE accounts SET balance = balance - 9999 WHERE account_id = 1006;
    ROLLBACK;
    ```

    This throws an error — `ROLLBACK` complains there's no
    transaction to roll back! And if you check David's balance
    afterward, the `-9999` change is **still there**, permanently.
    What's missing compared to Q2?
    """)
    return


@app.cell
def _(mo):
    q11 = mo.sql(
        f"""
        -- YOUR SQL HERE
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### 🌟 Q12. Bonus (optional — only if you finish early)

    Using the `safe_accounts` table from Q3, try inserting a row
    with a **negative** balance. This should also fail — same idea
    as Q4/Q5, but for the `CHECK` constraint instead of `PRIMARY
    KEY`/`NOT NULL`. That's three different constraint types, three
    different real errors, in one lab.
    """)
    return


@app.cell
def _(mo):
    q12 = mo.sql(
        f"""
        -- YOUR SQL HERE (bonus)
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## ✅ Exit Ticket — before you submit
    """)
    return


@app.cell
def _():
    exit_ticket = """
    1. One thing that clicked for you today:


    2. One thing about transactions/constraints that is still fuzzy or confusing:


    """
    return


if __name__ == "__main__":
    app.run()
