# Downloading Course Files

There are **three ways** to get the course files. Pick the one that suits you:

| # | Route | Best for | Account needed? |
|:-:|---|---|:-:|
| 1 | [**GitHub in your web browser**](#1-github-in-your-web-browser) | Reading slides and notebooks online; grabbing a single file | No |
| 2 | [**Download a ZIP file**](#2-download-a-zip-file--no-git-needed) | One week, ready to run | No |
| 3 | [**GitHub Desktop**](#3-github-desktop--optional) | The whole course on your laptop, updated with one click | Yes (free) |

Routes 2 and 3 give you the same files. Route 2 is all you need; route 3 is
optional.

## 1. GitHub in Your Web Browser

Open the course repository:
**<https://github.com/mahmoudparsian/OMIS-105>**. No account, nothing to install.

- **Read online:** click through the folders. GitHub shows slides (`.md`)
  and `README.md` files as formatted pages, and PDFs in the browser.
- **Download one file:** open the file, then click the **Download raw
  file** button (⤓) at the top right of the file view. A notebook usually
  also needs its data folder, so to *run* notebooks use route 2 or 3.
- **Download everything once:** on the repository page, green **Code**
  button → **Download ZIP**. You get the whole course (large, and no
  automatic updates: download again to get new files).

## 2. Download a ZIP File — No Git Needed

You do **not** need git to get the course files. Each week of the
course is ready as **one ZIP file**. Click a link, unzip the file,
and you have everything for that week.

### ⬇️ Download Links

| Week | Topic | Download |
|------|-------|----------|
| 1 | Database Foundations | [`week01-database-foundations.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week01-database-foundations.zip) |
| 2 | Relational Modeling | [`week02-relational-modeling.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week02-relational-modeling.zip) |
| 3 | SQL Basics | [`week03-sql-basics.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week03-sql-basics.zip) |
| 4 | SQL Aggregation | [`week04-sql-aggregation.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week04-sql-aggregation.zip) |
| 5 | SQL Joins | [`week05-sql-joins.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week05-sql-joins.zip) |
| 6 | Joins II | [`week06-sql-joins-2.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week06-sql-joins-2.zip) |
| 7 | Subqueries | [`week07-subqueries.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week07-subqueries.zip) |
| 8 | Database Design | [`week08-database-design.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week08-database-design.zip) |
| 9 | Ranking Functions | [`week09-ranking-functions.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week09-ranking-functions.zip) |
| 10 | Transactions & ACID | [`week10-transactions-acid.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/week10-transactions-acid.zip) |
| Review | Course Review, Weeks 1–10 (December 3) | [`REVIEW_of_10_WEEKS.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/REVIEW_of_10_WEEKS.zip) |
| Bonus | Project Integration (optional) | [`bonus-week11-project-integration.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/bonus-week11-project-integration.zip) |
| Bonus | Review & Modern Data (optional) | [`bonus-week12-review-modern-data.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/bonus-week12-review-modern-data.zip) |
| Bonus | Query Performance (optional) | [`bonus-week13-query-performance.zip`](https://github.com/mahmoudparsian/OMIS-105/releases/download/weekly-zips/bonus-week13-query-performance.zip) |

**Changed on October 27, 2026:** we added Joins II (Week 6) and
Subqueries (Week 7). Database Design, Query Performance, and
Transactions moved to Weeks 8–10. Project Integration and Modern Data
are now optional bonus weeks. If you saved an old link for Weeks 6–10,
please use the links above instead.

**Changed on November 5, 2026:** Week 9 now covers ranking functions
only, and its ZIP is `week09-ranking-functions.zip`. Indexes and query
performance moved to the optional Bonus Week 13.

### 🗂️ What Is Inside a ZIP File

Each ZIP file holds one folder with two folders inside it.
For example, `week03-sql-basics.zip` gives you:

```
week03-sql-basics/
├── lectures/   ← slides, demo notebooks, labs, quizzes, and data
└── review/     ← the review notebook, review notes, and data
```

`lectures/` is the week's folder from
[`weekly_lectures/`](../weekly_lectures). `review/` is the matching
folder from [`weekly_reviews/`](../weekly_reviews).

Each folder has its own `data/` folder. Nothing depends on another
week, so every week works on its own.

### 🍎 On a MacBook

1. Click the link for your week. The file goes to your **Downloads**
   folder.
2. Double-click the ZIP file. macOS creates a folder with the same
   name, for example `week03-sql-basics`.
3. Open **Terminal** and go into the folder you need:

   ```bash
   cd Downloads/week03-sql-basics/lectures
   ```

4. Open a notebook with Marimo:

   ```bash
   marimo edit
   ```

   Marimo opens in your browser and lists the notebooks in that
   folder. Click one to open it.

### 🪟 On Windows

1. Click the link for your week. The file goes to your **Downloads**
   folder.
2. Right-click the ZIP file and choose **Extract All…**, then click
   **Extract**.

   > ⚠️ Do **not** just double-click the ZIP and open the notebooks
   > from there. Windows only shows a preview, and the notebooks
   > cannot find their `data/` folder. Always **Extract All** first.

3. Windows puts the files in a folder named after the ZIP file, so
   you will see the week name **twice** in the path. This is normal:

   ```
   Downloads\week03-sql-basics\week03-sql-basics\lectures
   ```

4. Open **Command Prompt** and go into the folder you need:

   ```bat
   cd Downloads\week03-sql-basics\week03-sql-basics\lectures
   ```

5. Open a notebook with Marimo:

   ```bat
   marimo edit
   ```

   Marimo opens in your browser and lists the notebooks in that
   folder. Click one to open it.

If `marimo` is "not recognized" on either computer, see the
installation guide in
[`software_installation/`](../software_installation).

### 🔄 Getting Updates

The ZIP files are **rebuilt automatically** every time the course
files change. The link always gives you the newest version.

If you downloaded a week earlier, download it again to get any
updates. Before you do, save a copy of any notebook you changed, so
the new download does not replace your work.

You can see when the files were last updated on the
[Releases page](https://github.com/mahmoudparsian/OMIS-105/releases/tag/weekly-zips).
Look for the line that starts with **"Last updated"**.

## 3. GitHub Desktop — Optional

The ZIP files of route 2 are all you need. If you would rather get every update
with one click, you can use the free
[GitHub Desktop](https://desktop.github.com/) app (Mac and Windows).
This is **optional**.

**You need a free GitHub account.** GitHub Desktop asks you to sign in.
You won't upload anything: the account is only used to download the course.

**Once: create your GitHub account (about 5 minutes)**

1. Go to [github.com/signup](https://github.com/signup).
2. Enter your email (your SCU email or a personal one), a password, and a
   **username** (it is public, so a professional one, e.g. `jsmith-dev`).
3. Solve the short puzzle, then type the **code GitHub emails you**.
4. If GitHub asks about a plan, choose **Free**. You can skip the
   personalization questions.
5. If GitHub ever asks you to set up **two-factor authentication**, follow
   its steps (an authenticator app on your phone, or a passkey).

Already have a GitHub account? Use it.

**Once: download the course**

1. Install GitHub Desktop and open it.
2. Click **Sign in to GitHub.com**. Your browser opens: sign in with your
   GitHub account and click **Authorize**, then go back to GitHub Desktop.
   If it asks you to **configure Git** (name and email), keep the values
   it suggests and click **Finish**.
3. **File → Clone repository… → URL** tab, paste
   `https://github.com/mahmoudparsian/OMIS-105`, choose a folder (for
   example `Documents/GitHub`), and click **Clone**.

**Every time: get the newest files (a "pull")**

All in GitHub Desktop, no command line needed:

1. Open GitHub Desktop. At the top left, **Current repository** should
   show the course repository you cloned (if not, click it and choose it).
2. Click **Fetch origin** (top bar). GitHub Desktop checks for new files.
3. If the button now says **Pull origin** (with a number, e.g. "↓ 3"),
   click it. Your folder now has the newest files.
   If the button stays **Fetch origin**, you already have them.

Do this before each class and before you start a lab. To see the files,
click **Repository → Show in Finder** (Mac) or **Show in Explorer**
(Windows).

**Three rules, so updates always work**

1. ⚠️ **Work on a renamed copy, never on the original file.** `marimo edit`
   saves your changes into the notebook file itself, and a changed original
   can block the next pull. Before you start a lab or notebook, duplicate
   the file **in the same folder** (Mac Finder: **File → Duplicate**;
   Windows: copy and paste it) and rename the copy, for example
   `lastname_firstname_<original name>.py` (or the name your lab
   instructions ask for). Then open the copy: `marimo edit lastname_firstname_….py`.
   Same folder, so it still finds its data; a pull never touches your copy.
2. **If a pull is blocked by "changes",** you edited an original file.
   In the **Changes** tab (left), right-click that original file →
   **Discard changes…**, then pull again. Your own renamed copies are
   listed there too — leave them alone; they never block a pull. Avoid
   **Discard all changes**: it would also remove your copies (they go to
   the Trash / Recycle Bin).
3. **You still submit on Camino**, as the lab instructions say, never
   through GitHub.

## ❓ Common Questions

**What are "Source code (zip)" and "Source code (tar.gz)" on the
Releases page?**
GitHub adds these two files to every release automatically. They hold
the **whole** course repository, not a single week. Please ignore them
and download a `weekNN-….zip` file instead.

**Can I download a whole topic folder, like `tutorials/` or
`data_stories/`?**
Not as a ZIP file yet. These ZIP files cover the ten week folders only.
To get everything, use the green **Code** button on the
[repository page](https://github.com/mahmoudparsian/OMIS-105) and choose
**Download ZIP**.

**I already know git. Do I need these ZIP files?**
No. You can keep using `git clone` and `git pull`. The ZIP files hold
the same files.

**A link says "Not Found." What should I do?**
Check that you copied the whole link. If it still fails, tell me in
class or during office hours (see
[`QUESTIONS_and_OFFICE_HOURS.md`](./QUESTIONS_and_OFFICE_HOURS.md)).

---

*OMIS 105 — Introduction to Database Management Systems — Fall 2026*
