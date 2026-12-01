# DuckDB Mid-Transaction Business Rule Assertions

DuckDB does not have a built-in scalar `assert()` SQL function (unlike BigQuery or PostgreSQL's PL/pgSQL `ASSERT`), so executing `SELECT assert(...)` fails with a catalog error. Instead, DuckDB enforces mid-transaction business rules using **`error(message)` inside a `CASE` expression** or **`CHECK` constraints**.

When `error('...')` is evaluated inside a transaction, DuckDB immediately raises an exception, marks the active transaction as aborted, and discards all uncommitted writes upon `ROLLBACK` (or an attempted `COMMIT`).

---

## 1. Setup: Banking Schema & Sample Data

Using the same banking schema, assume we want to enforce a **daily transfer limit of `$500.00`** per transaction—a rule that depends on the transfer amount rather than a column's static range.

```sql
DROP TABLE IF EXISTS activity_log;
DROP TABLE IF EXISTS accounts;

CREATE TABLE accounts (
    account_id INTEGER PRIMARY KEY,
    owner_name VARCHAR NOT NULL,
    balance    DECIMAL(10, 2) NOT NULL CHECK (balance >= 0)
);

CREATE TABLE activity_log (
    log_id      INTEGER PRIMARY KEY,
    from_acct   INTEGER,
    to_acct     INTEGER,
    amount      DECIMAL(10, 2),
    status      VARCHAR,
    logged_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO accounts VALUES
    (101, 'Alice', 1000.00),
    (102, 'Bob',    500.00);
```

---

## 2. Emulating `assert()` with `CASE` + `error()`

Wrap a boolean condition inside a `SELECT CASE WHEN ... THEN error(...) END` statement. If the condition holds, the query returns `true` and the transaction proceeds; if it fails, `error()` aborts the transaction immediately.

### Case A: Business Rule Passes ($300 Transfer <= $500 Limit)

```sql
BEGIN TRANSACTION;

-- 1. Perform tentative updates
UPDATE accounts SET balance = balance - 300.00 WHERE account_id = 101;
UPDATE accounts SET balance = balance + 300.00 WHERE account_id = 102;

INSERT INTO activity_log (log_id, from_acct, to_acct, amount, status)
VALUES (1, 101, 102, 300.00, 'COMPLETED');

-- 2. Assert business rule: transfer amount must not exceed $500.00
SELECT CASE
    WHEN amount <= 500.00 THEN true
    ELSE error('Assertion failed: Transfer exceeds $500.00 single-transaction limit')
END AS assert_limit
FROM activity_log
WHERE log_id = 1;

COMMIT;
```

**Result:** `assert_limit` evaluates to `true`, `COMMIT` succeeds, and Alice's balance becomes `$700.00` while Bob's becomes `$800.00`.

---

### Case B: Business Rule Fails (`$600` Transfer > `$500` Limit)

Even though Alice has `$700.00` (so `CHECK (balance >= 0)` passes), the custom `error()` assertion catches the policy violation and aborts the transaction.

```sql
BEGIN TRANSACTION;

-- 1. Perform tentative updates (both pass table-level CHECK constraints)
UPDATE accounts SET balance = balance - 600.00 WHERE account_id = 101;
UPDATE accounts SET balance = balance + 600.00 WHERE account_id = 102;

INSERT INTO activity_log (log_id, from_acct, to_acct, amount, status)
VALUES (2, 101, 102, 600.00, 'PENDING');

-- 2. Assert business rule: triggers error() and aborts the transaction
SELECT CASE
    WHEN amount <= 500.00 THEN true
    ELSE error('Assertion failed: Transfer exceeds $500.00 single-transaction limit')
END AS assert_limit
FROM activity_log
WHERE log_id = 2;
-- Output: Invalid Input Error: Assertion failed: Transfer exceeds $500.00 single-transaction limit

-- 3. Clean up aborted transaction state (COMMIT here would also roll back)
ROLLBACK;
```

**Verify State After Abort:**

```sql
SELECT * FROM accounts ORDER BY account_id;
-- 101 | Alice | 700.00 (Unchanged from Case A)
-- 102 | Bob   | 800.00 (Unchanged from Case A)

SELECT * FROM activity_log;
-- Only log_id 1 exists; log_id 2 was rolled back
```

---

## 3. Reusable Assertion Macro

If you run multiple checks across student labs 
or scripts, define a SQL macro once at the top 
of your session to mimic `assert(condition, message)`:

```sql
CREATE OR REPLACE MACRO assert_true(cond, msg) AS
    CASE WHEN cond THEN true ELSE error(msg) END;

-- Usage inside a transaction:
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 600.00 WHERE account_id = 101;
SELECT assert_true(
    (SELECT balance FROM accounts WHERE account_id = 101) >= 200.00,
    'Minimum balance of $200.00 required'
);
ROLLBACK;
```