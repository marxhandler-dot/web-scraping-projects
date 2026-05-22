# =============================================================================
# database.py
# -----------------------------------------------------------------------------
# This file handles everything related to the database (a structured way to
# store and retrieve data). Think of a database like a digital filing cabinet
# where job listings are organized into labeled folders (called "tables").
#
# This file can:
#   1. Create the filing cabinet and its folders (initialize_db)
#   2. Add a new job listing (add_job)
#   3. Log a scraping session — i.e., record when the program went out to
#      collect job listings from the internet (add_scrape_job)
#   4. Search for jobs using filters (search_jobs)
#   5. Return summary statistics about the data (get_stats)
# =============================================================================

import sqlite3  # Built-in Python library for working with SQLite databases
                # (SQLite stores everything in a single local file — no server needed)

from config import DB_FILENAME, LIMIT
# DB_FILENAME: the name/path of the database file (e.g., "jobs.db")
# LIMIT: a cap on how many rows to return in summary queries (e.g., 10)


# =============================================================================
# TABLE DEFINITIONS
# -----------------------------------------------------------------------------
# These are SQL "blueprints" that describe the structure of each table.
# Each column is like a field on a paper form — it has a name and a data type.
# =============================================================================

# Blueprint for the main jobs table.
# Each row in this table = one job listing.
jobs_table = """CREATE TABLE IF NOT EXISTS jobs_table(
    id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Unique number assigned automatically to each job
    job_title TEXT NOT NULL,               -- e.g., "Software Engineer" (required)
    company_name TEXT NOT NULL,            -- e.g., "Acme Corp" (required)
    location TEXT NOT NULL,                -- e.g., "Manila, PH" (required)
    salary REAL,                           -- e.g., 75000.00 (optional — may not always be listed)
    description TEXT,                      -- Full job description text (optional)
    job_url TEXT UNIQUE,                   -- Web link to the job posting; UNIQUE prevents duplicates
    source TEXT NOT NULL,                  -- Which website this came from, e.g., "LinkedIn" (required)
    time_stamp TEXT NOT NULL,              -- When this job was added to our database (required)
    remote_flag BOOLEAN                    -- TRUE if the job is remote, FALSE if not
)"""

# Blueprint for the scrape_runs table.
# Each row = one "session" of going out and collecting job listings.
# This helps track when scraping happened, how many jobs were found, and if it succeeded.
scrape_runs = """CREATE TABLE IF NOT EXISTS scrape_runs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Unique ID for each scraping session
    source_site TEXT NOT NULL,             -- Which website was scraped (e.g., "Indeed")
    jobs_found INTEGER NOT NULL,           -- Total number of job listings found on the site
    jobs_added INTEGER NOT NULL,           -- How many were actually new and saved (vs. duplicates)
    start_time REAL NOT NULL,              -- When scraping started (stored as a Unix timestamp number)
    completion_time REAL NOT NULL,         -- When scraping finished
    status TEXT NOT NULL                   -- e.g., "success" or "failed"
)"""


# =============================================================================
# FUNCTION: initialize_db
# -----------------------------------------------------------------------------
# Sets up the database for first use. Creates the database file if it doesn't
# exist, and creates both tables if they haven't been made yet.
# ("IF NOT EXISTS" means it's safe to run this more than once — it won't
# delete your existing data.)
#
# Returns: a "connection" object — think of this as an open channel to the
# database that other functions will use to read/write data.
# =============================================================================
def initialize_db():
    connection = sqlite3.connect(DB_FILENAME)  # Open (or create) the database file
    connection.row_factory = sqlite3.Row       # Makes results behave like dictionaries
                                               # so we can access columns by name (e.g., job['salary'])
                                               # instead of by position (e.g., job[3])
    cursor = connection.cursor()               # A "cursor" is the tool we use to run SQL commands
    cursor.execute(jobs_table)                 # Create the jobs table (if it doesn't exist)
    cursor.execute(scrape_runs)                # Create the scrape_runs table (if it doesn't exist)
    connection.commit()                        # Save ("commit") these changes to the file
    return connection                          # Hand back the open connection for other functions to use


# =============================================================================
# FUNCTION: add_job
# -----------------------------------------------------------------------------
# Saves a single job listing to the database.
#
# Parameters: all the details about one job (title, company, etc.)
# Returns: 1 if the job was successfully added, 0 if it was skipped
#          (skipped means the job_url already existed — it's a duplicate)
# =============================================================================
def add_job(connection, job_title, company_name, location, salary, description, job_url, source, time_stamp, remote_flag):
    cursor = connection.cursor()
    cursor.execute(
        # INSERT OR IGNORE means: "Try to add this row. If the job_url already
        # exists (duplicate), silently skip it instead of throwing an error."
        """INSERT OR IGNORE INTO jobs_table(
            job_title, company_name, location, salary, description,
            job_url, source, time_stamp, remote_flag
        ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        # The ? placeholders are filled in by this tuple in order.
        # Using ? instead of inserting values directly protects against
        # "SQL injection" — a common security vulnerability.
        (job_title, company_name, location, salary, description, job_url, source, time_stamp, remote_flag)
    )
    connection.commit()          # Save the change to the database file
    row_count = cursor.rowcount  # rowcount is 1 if a row was added, 0 if it was skipped
    return row_count


# =============================================================================
# FUNCTION: add_scrape_job
# -----------------------------------------------------------------------------
# Logs a completed scraping session. This acts like an activity log — it
# records what happened each time the program went out to collect job listings.
#
# Parameters: details about the scraping run (site, counts, timing, result)
# Returns: 1 if the log entry was saved successfully
# =============================================================================
def add_scrape_job(connection, source_site, jobs_found, jobs_added, start_time, completion_time, status):
    cursor = connection.cursor()
    cursor.execute(
        """INSERT INTO scrape_runs(
            source_site, jobs_found, jobs_added, start_time, completion_time, status
        ) VALUES(?, ?, ?, ?, ?, ?)""",
        (source_site, jobs_found, jobs_added, start_time, completion_time, status)
    )
    connection.commit()
    row_count = cursor.rowcount
    return row_count


# =============================================================================
# FUNCTION: search_jobs
# -----------------------------------------------------------------------------
# Searches the jobs table using optional filters. All filters are optional —
# if you don't pass one, it's simply ignored and doesn't narrow the results.
#
# Parameters:
#   connection — open database connection
#   key_word   — filter by job title (e.g., "engineer" matches "Software Engineer")
#   location   — filter by location (e.g., "Manila" matches "Manila, PH")
#   remote     — if True, only return remote jobs
#   limit      — maximum number of results to return (e.g., 20)
#
# Returns: a list of job dictionaries (each job is a dict with named fields)
# =============================================================================
def search_jobs(connection, key_word, location, remote, limit):
    cursor = connection.cursor()

    # Start with a base query that selects everything
    query = "SELECT * FROM jobs_table"

    # We'll build up filter conditions and their values separately
    conditions = []  # List of condition strings, e.g., ["job_title LIKE ?", "location LIKE ?"]
    params = []      # Corresponding values for the ? placeholders

    # If a keyword was provided, add a title filter
    # LIKE with % wildcards means "contains" — so %engineer% matches "Software Engineer"
    if key_word is not None:
        conditions.append("job_title LIKE ?")
        params.append(f"%{key_word}%")

    # If a location was provided, add a location filter
    if location is not None:
        conditions.append("location LIKE ?")
        params.append(f"%{location}%")

    # If remote=True was passed, only return jobs flagged as remote
    if remote:
        conditions.append("remote_flag = ?")
        params.append(remote)

    # If any filters were added, attach them to the query with WHERE
    # Multiple conditions are joined with AND (all must be true)
    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    # If a result limit was given, cap the number of rows returned
    if limit is not None:
        query += " LIMIT ?"
        params.append(limit)

    # Run the final assembled query
    cursor.execute(query, params)
    job_results = cursor.fetchall()  # Retrieve all matching rows

    # Convert each database row into a plain Python dictionary
    # This makes the data easier to work with in the rest of the application
    jobs_list = [{
        'job_title': job['job_title'],
        'company_name': job['company_name'],
        'location': job['location'],
        'salary': job['salary'],
        'description': job['description'],
        'job_url': job['job_url'],
        'source': job['source'],
        'time_stamp': job['time_stamp'],
        'remote_flag': job['remote_flag']
    } for job in job_results]  # This is a "list comprehension" — a compact loop

    return jobs_list


# =============================================================================
# FUNCTION: get_stats
# -----------------------------------------------------------------------------
# Returns a summary/overview of the database. Useful for dashboards or
# status reports. Gathers four pieces of information:
#
#   1. total_jobs      — how many job listings are stored in total
#   2. recent_add      — the most recently added jobs (up to LIMIT)
#   3. src_breakdown   — how many jobs came from each source site
#   4. scrape_breakdown — the most recent scraping sessions (up to LIMIT)
#
# Returns: a single dictionary containing all four summaries
# =============================================================================
def get_stats(connection):
    cursor = connection.cursor()

    # --- Stat 1: Total number of jobs stored ---
    cursor.execute("SELECT COUNT(*) FROM jobs_table")  # COUNT(*) counts all rows
    total_jobs = cursor.fetchone()  # fetchone() gets a single result row

    # --- Stat 2: Most recently added jobs ---
    # ORDER BY time_stamp DESC = newest first; LIMIT caps the number returned
    cursor.execute(
        "SELECT job_title, company_name, time_stamp FROM jobs_table ORDER BY time_stamp DESC LIMIT ?",
        (LIMIT,)
    )
    recent_add = cursor.fetchall()
    # Convert rows to a list of plain dictionaries
    recent_results = [{
        'job_title': added['job_title'],
        'company_name': added['company_name'],
        'time_stamp': added['time_stamp']
    } for added in recent_add]

    # --- Stat 3: Job counts grouped by source website ---
    # GROUP BY source bundles all rows from the same source together
    # COUNT(*) then counts how many rows are in each group
    # ORDER BY jobs_added DESC = most-active source first
    cursor.execute(
        "SELECT source, COUNT(*) AS jobs_added FROM jobs_table GROUP BY source ORDER BY jobs_added DESC"
    )
    src_breakdown = cursor.fetchall()
    src_results = [{
        'source': src['source'],
        'jobs_added': src['jobs_added']
    } for src in src_breakdown]

    # --- Stat 4: Most recent scraping sessions ---
    cursor.execute(
        "SELECT start_time, completion_time, jobs_found, jobs_added, status FROM scrape_runs ORDER BY start_time DESC LIMIT ?",
        (LIMIT,)
    )
    scrape_breakdown = cursor.fetchall()
    scrape_results = [{
        'start_time': scrape['start_time'],
        'completion_time': scrape['completion_time'],
        'jobs_found': scrape['jobs_found'],
        'jobs_added': scrape['jobs_added'],
        'status': scrape['status']
    } for scrape in scrape_breakdown]

    # Bundle all four summaries into one dictionary and return it
    results = {
        "total_jobs": int(total_jobs[0]),       # Convert from sqlite Row to a plain integer
        "recent_add": recent_results,
        "src_breakdown": src_results,
        "scrape_breakdown": scrape_results
    }
    return results