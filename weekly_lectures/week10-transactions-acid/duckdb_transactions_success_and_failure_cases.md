# DuckDB Banking Transactions: Success & Failure Cases

DuckDB enforces ACID guarantees using `BEGIN TRANSACTION`, `COMMIT`, and `ROLLBACK`, paired with table constraints such as `CHECK` to prevent invalid states. Below is a complete, runnable SQL script containing a banking schema, sample records, and two independent transaction cases: one that succeeds and records an audit log, and one that fails and rolls back all partial changes.

---

## 1. Banking Schema & Sample Records

The `accounts` table enforces a `CHECK (balance >= 0)` constraint so an account cannot be overdrawn. The `activity_log` table records audit entries within the same transaction.

```sql
-- Clean slate
DROP TABLE IF EXISTS activity_log;
DROP TABLE IF EXISTS accounts;

-- 1. Accounts table with a non-negative balance rule
CREATE TABLE accounts (
    account_id INTEGER PRIMARY KEY,
    owner_name VARCHAR NOT NULL,
    balance    DECIMAL(10, 2) NOT NULL CHECK (balance >= 0)
);

-- 2. Activity log table for auditing transfers
CREATE TABLE activity_log (
    log_id      INTEGER PRIMARY KEY,
    from_acct   INTEGER,
    to_acct     INTEGER,
    amount      DECIMAL(10, 2),
    status      VARCHAR,
    logged_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Sample seed data
INSERT INTO accounts (account_id, owner_name, balance) 
VALUES
    (101, 'Alice',   1000.00),
    (102, 'Bob',      500.00),
    (103, 'Charlie',  150.00);

INSERT INTO activity_log (log_id, from_acct, to_acct, amount, status) 
VALUES
    (1, NULL, 101, 1000.00, 'INITIAL_DEPOSIT'),
    (2, NULL, 102,  500.00, 'INITIAL_DEPOSIT'),
    (3, NULL, 103,  150.00, 'INITIAL_DEPOSIT');

-- Verify initial state
SELECT * FROM accounts ORDER BY account_id;
```

---

## 2. Case 1: Successful Transaction (With Activity Log)

**Scenario:** Alice (`101`) transfers **$250.00** to Bob (`102`). Both balance updates and the activity log insert are wrapped in a single transaction so they succeed together.

```sql
BEGIN TRANSACTION;

-- Step 1: Deduct $250 from Alice (1000.00 -> 750.00)
UPDATE accounts
SET balance = balance - 250.00
WHERE account_id = 101;

-- Step 2: Credit $250 to Bob (500.00 -> 750.00)
UPDATE accounts
SET balance = balance + 250.00
WHERE account_id = 102;

-- Step 3: Record the transfer in the activity log as part of the same transaction
INSERT INTO activity_log (log_id, from_acct, to_acct, amount, status)
VALUES (4, 101, 102, 250.00, 'COMPLETED');

COMMIT;
```

**Verify Case 1 Results:**

```sql
SELECT * FROM accounts ORDER BY account_id;
-- 101 | Alice   | 750.00
-- 102 | Bob     | 750.00
-- 103 | Charlie | 150.00

SELECT * FROM activity_log ORDER BY log_id;
-- Includes log_id 4 (101 -> 102, 250.00, COMPLETED)
```

---

## 3. Case 2: Failed Transaction (Overdraft Constraint Violation)

**Scenario:** Charlie (`103`, balance **$150.00**) attempts to transfer **$400.00** to Alice (`101`). Even though crediting Alice or inserting a log entry works individually, deducting $400.00 from Charlie violates `CHECK (balance >= 0)`. When DuckDB hits the error, the transaction enters an aborted state and `ROLLBACK` discards all uncommitted steps.

```sql
BEGIN TRANSACTION;

-- Step 1: Credit $400 to Alice (tentatively 750.00 -> 1150.00)
UPDATE accounts
SET balance = balance + 400.00
WHERE account_id = 101;

-- Step 2: Tentatively write to the activity log
INSERT INTO activity_log (log_id, from_acct, to_acct, amount, status)
VALUES (5, 103, 101, 400.00, 'PENDING');

-- Step 3: Attempt to deduct $400 from Charlie (150.00 - 400.00 = -250.00)
-- FAILS with: Constraint Error: CHECK constraint failed on table accounts
UPDATE accounts
SET balance = balance - 400.00
WHERE account_id = 103;

-- Because Step 3 failed, commit is rejected; issue ROLLBACK to clean up the session
ROLLBACK;
```

*(Note: If you run `COMMIT;` instead of `ROLLBACK;` after Step 3 fails, DuckDB refuses to commit an aborted transaction and still rolls back all changes.)*

**Verify Case 2 Results:**

```sql
SELECT * FROM accounts ORDER BY account_id;
-- 101 | Alice   | 750.00  (Alice did NOT keep the $400 credit)
-- 102 | Bob     | 750.00
-- 103 | Charlie | 150.00  (Charlie's balance is untouched)

SELECT * FROM activity_log ORDER BY log_id;
-- Only log_ids 1 through 4 exist; log_id 5 was discarded on rollback
```

---

## Summary of Behavior

| Case | Statements Executed | Outcome | Database State |
| :--- | :--- | :--- | :--- |
| **Case 1** | Debit `101`, Credit `102`, Insert `log_id = 4`, `COMMIT` | **Success** | Balances updated (`750.00` / `750.00`); `log_id = 4` persisted. |
| **Case 2** | Credit `101`, Insert `log_id = 5`, Debit `103` (fails `CHECK`), `ROLLBACK` | **Aborted** | All uncommitted updates and `log_id = 5` discarded; balances unchanged. |