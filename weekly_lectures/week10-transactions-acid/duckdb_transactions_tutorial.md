---

marp: true
theme: default
paginate: true
backgroundColor: #ffffff
color: #1e293b
style: |
  section {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    font-size: 24px;
  }
  h1 {
    color: #0f172a;
    border-bottom: 3px solid #eab308;
    padding-bottom: 8px;
  }
  h2 {
    color: #b45309;
  }
  code {
    background-color: #f1f5f9;
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 0.9em;
  }
  pre {
    background-color: #0f172a;
    color: #f8fafc;
    border-radius: 8px;
    padding: 16px;
    font-size: 0.78em;
  }
  table {
    font-size: 0.85em;
    width: 100%;
  }
  th {
    background-color: #fef08a;
    color: #0f172a;
  }
  blockquote {
    background: #fef9c3;
    border-left: 5px solid #eab308;
    padding: 10px 15px;
    font-size: 0.9em;
  }
  
---

# 🦆 Mastering Database Transactions in DuckDB

**Duration:** 60 Minutes  
**Prerequisites:** Basic DuckDB (`CREATE`, `INSERT`, `SELECT`, `UPDATE`)  
**Goal:** Understand *why* transactions exist, ACID properties, and how to use `BEGIN`, `COMMIT`, and `ROLLBACK` using a banking database.

---

## ⏱️ Lesson Pacing Guide (60 Minutes)

* **00:00 – 10:00 | Part 1:** The "Why" — The Danger of Auto-Commit
* **10:00 – 20:00 | Part 2:** Setting up our Banking Schema & Data
* **20:00 – 35:00 | Part 3:** Core Commands (`BEGIN`, `COMMIT`, `ROLLBACK`)
* **35:00 – 45:00 | Part 4:** ACID Properties Explained Simply
* **45:00 – 55:00 | Part 5:** Hands-On Student Challenges
* **55:00 – 60:00 | Part 6:** Cheat Sheet & Solution Key

---

<!-- _class: lead -->
# Part 1: The "Why"
### What happens when things go wrong? (10 Mins)

---

## What is a Transaction?

In simple terms, a **transaction** is a single unit of work made up of one or more database operations.

* Think of it like a **shopping cart**:
  * You put multiple items in.
  * You either pay for **all** of them at once, or abandon the cart and buy **nothing**.
  * You never pay for half a shoe!

---

## The Default Behavior: Auto-Commit

By default, DuckDB runs in **Auto-Commit mode**:
* Every single SQL statement is treated as its own mini-transaction.
* Changes are saved permanently the millisecond each statement finishes.

### 🚨 The Banking Nightmare
Alice wants to send **\$200** to Bob:

1. Subtract \$200 from Alice's account. *(Saved immediately!)*

2. 💥 **CRASH / POWER OUTAGE** 💥

3. Add \$200 to Bob's account. *(Never runs!)*

**Result:** Alice loses \$200, Bob gets \$0, and **\$200 vanishes into thin air.**

---

<!-- _class: lead -->
# Part 2: Banking Schema Setup
### Creating our sandbox environment (10 Mins)

---

## Step 1: Create the Banking Tables

Notice the `CHECK` constraint—a bank shouldn't allow negative balances!

```sql
DROP TABLE IF EXISTS transfer_logs;
DROP TABLE IF EXISTS accounts;

CREATE TABLE accounts (
    account_id INTEGER PRIMARY KEY,
    owner_name VARCHAR NOT NULL,
    balance DECIMAL(10, 2) NOT NULL CHECK (balance >= 0)
);

CREATE TABLE transfer_logs (
    log_id INTEGER PRIMARY KEY,
    from_account INTEGER,
    to_account INTEGER,
    amount DECIMAL(10, 2),
    transfer_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## Step 2: Insert Sample Data

Let's add three customers and verify our starting state:

```sql
INSERT INTO accounts VALUES 
    (1, 'Alice', 1000.00),
    (2, 'Bob', 500.00),
    (3, 'Charlie', 250.00);

SELECT * FROM accounts;
```

| account_id | owner_name | balance |
| :--- | :--- | :--- |
| 1 | Alice | 1000.00 |
| 2 | Bob | 500.00 |
| 3 | Charlie | 250.00 |

---

<!-- _class: lead -->
# Part 3: Core Commands
### `BEGIN`, `COMMIT`, and `ROLLBACK` (15 Mins)

---

## Taking Manual Control

To turn off Auto-Commit and group statements together, we use three commands:

1. **`BEGIN TRANSACTION;` (or `BEGIN;`):**  
   Starts a "safe sandbox." Changes are temporary and hidden from other users.
2. **`COMMIT;`:**  
   Saves all changes made since `BEGIN` permanently to disk.
3. **`ROLLBACK;`:**  
   Undoes *everything* since `BEGIN` and rewinds the database back to its original state.

---

## Lab A: A Successful Transfer (`BEGIN` + `COMMIT`)

Transfer **\$200.00** from **Alice (ID 1)** to **Bob (ID 2)** and log it:

```sql
BEGIN TRANSACTION;

-- 1. Deduct $200 from Alice
UPDATE accounts SET balance = balance - 200.00 WHERE account_id = 1;

-- 2. Add $200 to Bob
UPDATE accounts SET balance = balance + 200.00 WHERE account_id = 2;

-- 3. Record in ledger
INSERT INTO transfer_logs (log_id, from_account, to_account, amount)
VALUES (101, 1, 2, 200.00);

COMMIT; -- Make all 3 steps permanent!
```

**Result:** Alice = `$800.00`, Bob = `$700.00`, Log `101` saved.

---

## Lab B: Recovering from Mistakes (`ROLLBACK`)

A teller accidentally adds **\$500.00** to Alice's account, realizes the mistake, and cancels:

```sql
BEGIN TRANSACTION;

UPDATE accounts SET balance = balance + 500.00 WHERE account_id = 1;

-- Temporarily shows $1300.00 inside our sandbox!
SELECT * FROM accounts;

-- Abort! Undo everything since BEGIN
ROLLBACK;

-- Alice is safely back to $800.00
SELECT * FROM accounts;
```

---

## Lab C: Mid-Transaction Constraint Failure

What if **Charlie (\$250.00)** tries to send **\$300.00** to **Bob**?

```sql
BEGIN TRANSACTION;

-- 1. Give Bob $300 (Succeeds!)
UPDATE accounts SET balance = balance + 300.00 WHERE account_id = 2;

-- 2. Take $300 from Charlie (FAILS: CHECK balance >= 0!)
UPDATE accounts SET balance = balance - 300.00 WHERE account_id = 3;
```

> **⚠️ DuckDB Rule:** When an error occurs mid-transaction, DuckDB enters an **aborted state** and refuses further commands until you run `ROLLBACK;`.

```sql
ROLLBACK; -- Bob does NOT keep the $300!
```

---

<!-- _class: lead -->
# Part 4: ACID Properties
### Explained Simply (10 Mins)

---

## The 4 Rules of Reliable Databases (ACID)

| Letter | Principle | Banking Analogy | How DuckDB Handles It |
| :--- | :--- | :--- | :--- |
| **A** | **Atomicity** *(All or Nothing)* | Either *both* Alice loses \$200 and Bob gains \$200, or *neither* happens. | Tracks changes in memory/WAL; discards all on `ROLLBACK`. |
| **C** | **Consistency** *(Follow Rules)* | Total bank money stays valid; no negative balances (`-$50`). | Enforced via data types, `PRIMARY KEY`, and `CHECK` rules. |
| **I** | **Isolation** *(Don't Peek)* | Another teller won't see missing money mid-transfer. | **MVCC** gives every reader a clean, consistent snapshot. |
| **D** | **Durability** *(Saved in Stone)* | Once `COMMIT` finishes, a power outage won't erase it. | Flushes committed changes safely to disk. |

> **💡 DuckDB Note:** DuckDB supports **one active transaction per connection** (no nested `BEGIN` or `SAVEPOINT` statements).

---

<!-- _class: lead -->
# Part 5: Student Challenges
### Hands-On Practice Lab (10 Mins)

---

## Practice Exercises

### Exercise 1: The Bank Fee
Charge a **\$10.00 maintenance fee** to every account with **less than \$750.00**.
* Start a transaction, update qualifying rows, verify with `SELECT`, and `COMMIT`.

### Exercise 2: The Fat-Finger Mistake
A junior dev forgets the `WHERE` clause inside a transaction: `UPDATE accounts SET balance = 0;`.
* Run this inside a transaction, verify everyone is at `$0.00`, then save the bank using `ROLLBACK;`!

### Exercise 3: Full Transfer Pipeline
Write a complete transaction transferring **\$150.00** from **Bob (ID 2)** to **Charlie (ID 3)**, and log it in `transfer_logs` as `log_id = 102`.

---

<!-- _class: lead -->
# Part 6: Cheat Sheet & Solutions
### Wrap-Up (5 Mins)

---

## Quick Reference Cheat Sheet

```sql
BEGIN TRANSACTION;  -- Start manual transaction mode (alias: BEGIN;)
COMMIT;             -- Save all changes permanently
ROLLBACK;           -- Undo all changes since BEGIN (alias: ABORT;)
```

### Key Takeaways
1. Auto-commit saves every single query immediately.
2. Wrap multi-step updates in `BEGIN` and `COMMIT` so they succeed or fail together.
3. If an error occurs inside a transaction in DuckDB, run `ROLLBACK;` to reset your session.

---

## Instructor Solution Key

```sql
-- Solution 1: The Bank Fee
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 10.00 WHERE balance < 750.00;
COMMIT;

-- Solution 2: The Fat-Finger Mistake
BEGIN TRANSACTION;
UPDATE accounts SET balance = 0;
ROLLBACK;

-- Solution 3: Full Transfer Pipeline
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 150.00 WHERE account_id = 2;
UPDATE accounts SET balance = balance + 150.00 WHERE account_id = 3;
INSERT INTO transfer_logs (log_id, from_account, to_account, amount)
VALUES (102, 2, 3, 150.00);
COMMIT;
```