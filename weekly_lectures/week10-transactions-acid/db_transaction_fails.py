"""
A transaction that FAILS: 

try to move $600 from Alice (who has only $500) to Bob.

Run it from a terminal:
    python3 transaction_fails.py

The first UPDATE (Bob +600) works. 

The second (Alice -600) breaks the rule CHECK (balance >= 0), 
so the program calls ROLLBACK and BOTH changes are undone:
all or nothing (atomicity). 

Bob does not keep the $600.
"""

import duckdb


def show(con, title):
    """Print every account and the total money in the bank."""
    print(title)
    rows = con.execute("SELECT id, owner, balance FROM accounts ORDER BY id").fetchall()
    for id, owner, balance in rows:
        print(f"   {id}  {owner:<6} ${balance}")
    total = con.execute("SELECT SUM(balance) FROM accounts").fetchall()[0][0]
    print(f"   total: ${total}\n")


con = duckdb.connect()  # an in-memory database: it starts empty every run

# the accounts table, with its rules: no balance may go below $0
con.execute("""
    CREATE TABLE accounts (
        id      INTEGER PRIMARY KEY,
        owner   VARCHAR NOT NULL,
        balance DECIMAL(10, 2) NOT NULL CHECK (balance >= 0)
    )
""")
con.execute("INSERT INTO accounts VALUES (1, 'Alice', 500.00), (2, 'Bob', 200.00)")
show(con, "Before the transfer:")

amount = 600
try:
    con.execute("BEGIN")
    con.execute("UPDATE accounts SET balance = balance + ? WHERE id = 2", [amount])  # Bob receives: works
    print(f"   step 1 done: Bob +${amount} (not saved yet)")
    con.execute("UPDATE accounts SET balance = balance - ? WHERE id = 1", [amount])  # Alice pays: fails
    print(f"   step 2 done: Alice -${amount}")
    con.execute("COMMIT")
    print(f"✅ COMMIT: ${amount} moved from Alice to Bob.\n")
except Exception as e:
    con.execute("ROLLBACK")
    print(f"❌ ROLLBACK: {str(e).splitlines()[0]}\n")

show(con, "After the transfer (nothing changed):")
con.close()
