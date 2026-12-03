import marimo

__generated_with = "0.23.9"
app = marimo.App(width="medium")

@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # OMIS 105 — Week 10: Transactions & ACID
    ## Lab 2 — Rollbacks, Constraints & Isolation · Instructor

    Work with a **Banking** database. Understand ACID properties — Atomicity, Consistency, Isolation, Durability — through SQL transactions, rollbacks, and constraint enforcement. Run the setup cells first, then each question. Answers are filled in.

    ⚠️⚠️ **Read `week10_lab_04_design_notes.md` before class.** The
    original `accounts` table had **no `PRIMARY KEY` or `NOT NULL`
    constraint at all** (it was built with `CREATE TABLE AS SELECT`,
    which never carries constraints) — Q4's "duplicate primary key"
    insert **silently succeeded** on the original data, corrupting the
    table with a real duplicate row that then propagated into every
    later question. Q5 additionally had a literal typo
    (`INSELECT * FROM ...`) that would crash outright. Both are fixed
    below by declaring `accounts` with real constraints.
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

    ✍️ **Explain it (sample answer):** "Without `BEGIN`/`COMMIT`, if the
    first `UPDATE` succeeded and something failed before the second one
    ran, money would vanish — deducted from one account, never credited
    to the other. Wrapping both in a transaction guarantees they succeed
    or fail *together* — that's atomicity: 'all or nothing.'"
    """)
    return

@app.cell
def _(accounts, mo):
    q1 = mo.sql(
        f"""
        -- without BEGIN/COMMIT, a failure between the two UPDATEs
        -- would make money vanish -- atomicity guarantees all-or-nothing
        BEGIN;
        UPDATE accounts SET balance = balance - 300 WHERE account_id = 1001;
        UPDATE accounts SET balance = balance + 300 WHERE account_id = 1002;
        COMMIT;
        SELECT account_id, balance FROM accounts WHERE account_id IN (1001,1002);
        """
    )
    return

@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q2. Demonstrate ROLLBACK: attempt a debit, then roll back — balance should be unchanged.

    🔮 **Predict first:** `$1,500` — unchanged. `ROLLBACK` discards
    everything since `BEGIN`, as if it never happened.
    """)
    return

@app.cell
def _(accounts, mo):
    q2 = mo.sql(
        f"""
        -- Predict: final balance = 1500 (unchanged)
        BEGIN;
        UPDATE accounts SET balance = balance - 9999 WHERE account_id = 1006;
        SELECT balance FROM accounts WHERE account_id = 1006;  -- shows tentative value
        ROLLBACK;
        SELECT balance FROM accounts WHERE account_id = 1006;  -- back to original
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
    safe_accounts = mo.sql(
        f"""
        CREATE TABLE safe_accounts (
          id      INTEGER PRIMARY KEY,
          owner   VARCHAR,
          balance DECIMAL(10,2) CHECK (balance >= 0)
        );
        INSERT INTO safe_accounts VALUES (1,'Test',100);
        SELECT * FROM safe_accounts;
        """
    )
    return

@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q4. Try inserting a duplicate primary key and observe the error (Consistency).

    ⚠️ **This cell is supposed to fail.** With `account_id` correctly
    declared `PRIMARY KEY` above, DuckDB raises:

    `Constraint Error: Duplicate key "account_id: 1001" violates`
    `primary key constraint.`

    That error message **is** the correct answer — it's Consistency
    doing its job, refusing to let the database enter an invalid state.
    """)
    return

@app.cell
def _(accounts, mo):
    q4 = mo.sql(
        f"""
        -- This raises a real constraint violation error -- that's the point:
        INSERT INTO accounts VALUES (1001,'Duplicate',0,'Checking','2024-01-01');
        """
    )
    return

@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q5. Add a NOT NULL constraint — create a table where `owner` cannot be NULL, then try to violate it.

    ⚠️ **This cell is also supposed to fail.** DuckDB raises:

    `Constraint Error: NOT NULL constraint failed: nn_accounts.owner`
    """)
    return

@app.cell
def _(mo):
    nn_accounts = mo.sql(
        f"""
        CREATE TABLE nn_accounts (
          id    INTEGER PRIMARY KEY,
          owner VARCHAR NOT NULL,
          balance DECIMAL(10,2)
        );
        INSERT INTO nn_accounts VALUES (1, NULL, 100);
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
def _(accounts, mo, transactions):
    q6 = mo.sql(
        f"""
        SELECT a.account_id, a.owner, a.balance AS current_balance,
               COALESCE(SUM(CASE WHEN t.txn_type='Credit' THEN t.amount ELSE -t.amount END),0) AS txn_net
        FROM accounts a
        LEFT JOIN transactions t ON a.account_id = t.account_id
        GROUP BY a.account_id, a.owner, a.balance;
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
def _(accounts, mo):
    q7 = mo.sql(
        f"""
        BEGIN;
        UPDATE accounts SET balance = balance - 10000 WHERE account_id = 1008; -- Frank has only $400
        SELECT balance FROM accounts WHERE account_id = 1008;
        ROLLBACK;
        SELECT balance FROM accounts WHERE account_id = 1008;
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
def _(accounts, audit_log, mo):
    q8 = mo.sql(
        f"""
        INSERT INTO audit_log VALUES
          (5,'MANUAL_CORRECTION','accounts',1008,'2024-06-01 12:00','admin');
        SELECT * FROM audit_log;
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
def _(mo, transactions):
    q9 = mo.sql(
        f"""
        SELECT account_id, COUNT(*) AS txn_count
        FROM transactions
        GROUP BY account_id
        HAVING COUNT(*) > 2;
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
def _(accounts, mo):
    q10 = mo.sql(
        f"""
        BEGIN;
        INSERT INTO accounts VALUES (1009,'New Customer',0,'Checking','2024-06-01');
        COMMIT;
        SELECT * FROM accounts WHERE account_id = 1009;
        """
    )
    return

@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Q11. 🐞 Debug it

    Broken query:

    ```sql
    UPDATE accounts SET balance = balance - 9999 WHERE account_id = 1006;
    ROLLBACK;
    ```

    **The error:**

    `TransactionContext Error: cannot rollback - no transaction is`
    `active`

    **Why:** with no `BEGIN`, DuckDB runs the `UPDATE` in **autocommit**
    mode — it commits immediately, on its own, the instant it finishes.
    By the time `ROLLBACK` runs, there is no open transaction left to
    undo — the damage (David's balance is now `-8,499`) is already
    permanent.

    **The fix:** `BEGIN` first — see Q2.

    **Talking point for class:** `ROLLBACK` only works on changes made
    *inside* an open transaction. Outside of one, every statement
    commits the instant it runs, with no undo available at all.
    """)
    return

@app.cell
def _(accounts, mo):
    q11 = mo.sql(
        f"""
        BEGIN;
        UPDATE accounts SET balance = balance - 9999 WHERE account_id = 1006;
        ROLLBACK;
        SELECT balance FROM accounts WHERE account_id = 1006;
        """
    )
    return

@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### 🌟 Q12. Bonus (optional)

    Insert a negative balance into `safe_accounts` — should also fail.

    `Constraint Error: CHECK constraint failed on table safe_accounts`
    `with expression CHECK((balance >= 0))`

    Three constraint types, three real errors: `PRIMARY KEY` (Q4),
    `NOT NULL` (Q5), `CHECK` (here).
    """)
    return

@app.cell
def _(mo, safe_accounts):
    q12 = mo.sql(
        f"""
        INSERT INTO safe_accounts VALUES (2, 'Overdrawn', -50);
        """
    )
    return

@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## ✅ Exit Ticket — before you submit

    (Instructor copy — read a few out loud, anonymously, next class.)
    """)
    return

@app.cell
def _():
    exit_ticket = """
    1. One thing that clicked for you today:


    2. One thing about transactions/constraints that is still fuzzy or confusing:


    """
    return (exit_ticket,)

if __name__ == "__main__":
    app.run()
