# =============================================================================
# database.py
# -----------------------------------------------------------------------------
# All SQLite interaction lives here: schema init, writes, and reads.
# Callers are responsible for opening and closing connections; this module
# never holds a persistent connection of its own.
# =============================================================================

import sqlite3
from config import DB_FILENAME, LIMIT


# -----------------------------------------------------------------------------
# Schema definitions
# -----------------------------------------------------------------------------

# job_url carries a UNIQUE constraint — the primary deduplication mechanism.
# INSERT OR IGNORE in add_job() relies on this to silently drop duplicates.
jobs_table = """CREATE TABLE IF NOT EXISTS jobs_table(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_title TEXT NOT NULL,
    company_name TEXT NOT NULL,
    location TEXT NOT NULL,
    salary REAL,
    description TEXT,
    job_url TEXT UNIQUE,
    source TEXT NOT NULL,
    time_stamp TEXT NOT NULL,
    remote_flag BOOLEAN
)"""

# Audit log for scrape sessions. start_time and completion_time are stored
# as human-readable strings (not Unix timestamps) — see scraper.py for formatting.
scrape_runs = """CREATE TABLE IF NOT EXISTS scrape_runs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_site TEXT NOT NULL,
    jobs_found INTEGER NOT NULL,
    jobs_added INTEGER NOT NULL,
    start_time REAL NOT NULL,
    completion_time REAL NOT NULL,
    status TEXT NOT NULL
)"""


def initialize_db():
    """
    Create (or open) the SQLite database and apply the schema.

    sqlite3.connect() creates the file if it doesn't exist yet, so this
    function is safe to call on every app start-up — it won't wipe existing data.
    row_factory=sqlite3.Row makes result rows behave like dictionaries, so
    columns can be accessed by name (row['job_title']) instead of by index (row[0]).

    Returns:
        connection: An open sqlite3 Connection object. The caller owns this
                    connection and is responsible for closing it when done.
    """
    connection = sqlite3.connect(DB_FILENAME)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    cursor.execute(jobs_table)
    cursor.execute(scrape_runs)
    connection.commit()  # Persist the schema changes to disk.
    return connection


def add_job(connection, job_title, company_name, location, salary, description, job_url, source, time_stamp, remote_flag):
    """
    Insert a single job into jobs_table, skipping it silently if it already exists.

    INSERT OR IGNORE works in tandem with the UNIQUE constraint on job_url:
    if a row with that URL already exists, SQLite discards the insert and sets
    cursor.rowcount to 0 instead of raising an error. This is the key
    deduplication mechanism — no try/except needed.

    Args:
        connection: An open sqlite3 Connection (created by initialize_db).
        job_title, company_name, location: Core fields; NOT NULL in the schema.
        salary: Optional (REAL); pass None if unavailable.
        description: Optional (TEXT); pass None if unavailable.
        job_url: Must be unique per job; drives deduplication.
        source: Name of the site this job was scraped from (e.g. "Indeed").
        time_stamp: When this job was scraped, as a formatted string.
        remote_flag: Boolean indicating whether the job is remote.

    Returns:
        int: 1 if the row was inserted, 0 if it was a duplicate and skipped.
    """
    cursor = connection.cursor()
    cursor.execute(
        """INSERT OR IGNORE INTO jobs_table(
            job_title, company_name, location, salary, description,
            job_url, source, time_stamp, remote_flag
        ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        # Passing values as a tuple (the second argument) uses parameterised queries.
        # This prevents SQL injection — user-supplied strings are never interpolated
        # directly into the SQL text.
        (job_title, company_name, location, salary, description, job_url, source, time_stamp, remote_flag)
    )
    connection.commit()
    row_count = cursor.rowcount  # 1 = inserted, 0 = skipped (duplicate).
    return row_count


def add_scrape_job(connection, source_site, jobs_found, jobs_added, start_time, completion_time, status):
    """
    Append a scrape session record to the scrape_runs audit table.

    Every call always inserts a new row — there is no upsert or update logic.
    This means the full history of scrape sessions is retained for debugging
    and monitoring, even if the same source site is scraped many times.

    Args:
        connection: An open sqlite3 Connection.
        source_site: Name of the site that was scraped (e.g. "Indeed").
        jobs_found: Total jobs found on the site during this run.
        jobs_added: Subset of jobs_found that were actually new and written to the DB.
        start_time: When the scrape began (formatted string from scraper.py).
        completion_time: When the scrape finished.
        status: Outcome string, e.g. "success" or "error".

    Returns:
        int: rowcount (always 1 on success, since this is a plain INSERT).
    """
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


def search_jobs(connection, key_word, location, remote, limit):
    """
    Query jobs_table with any combination of filters, all of which are optional.

    The WHERE clause is built dynamically: each filter is only added when its
    argument is non-None (or non-False for the boolean remote flag). This avoids
    the complexity of writing separate queries for every possible filter combination.

    LIKE with % wildcards on both sides (e.g. '%python%') gives substring matching:
    a keyword of "python" will match "senior python developer" and "python (remote)".
    This is intentionally case-insensitive in SQLite's default configuration.

    Args:
        connection: An open sqlite3 Connection.
        key_word: Optional string to match against job_title.
        location: Optional string to match against the location column.
        remote: Boolean; if True, only remote jobs are returned.
        limit: Optional int; caps the number of results returned.

    Returns:
        list[dict]: A list of job dictionaries, each with the full set of
                    job columns. Empty list if no jobs match.
    """
    cursor = connection.cursor()
    query = "SELECT * FROM jobs_table"

    # These two lists grow together: conditions holds the SQL fragments
    # and params holds the corresponding values. They must always stay in
    # sync because cursor.execute() matches ? placeholders to params by position.
    conditions = []
    params = []

    if key_word is not None:
        conditions.append("job_title LIKE ?")
        params.append(f"%{key_word}%")  # % on both sides = substring match.

    if location is not None:
        conditions.append("location LIKE ?")
        params.append(f"%{location}%")

    if remote:
        # Only add the remote filter when remote is truthy (True / 1).
        # Falsy values (False, None, 0) mean "don't filter by remote" —
        # not "show only non-remote jobs".
        conditions.append("remote_flag = ?")
        params.append(remote)

    if conditions:
        # " AND ".join(conditions) stitches the list of filter strings together,
        # e.g. ["job_title LIKE ?", "remote_flag = ?"] becomes
        # "job_title LIKE ? AND remote_flag = ?"
        query += " WHERE " + " AND ".join(conditions)

    if limit is not None:
        # Appended last so LIMIT always comes after WHERE in the final SQL string.
        query += " LIMIT ?"
        params.append(limit)

    cursor.execute(query, params)
    job_results = cursor.fetchall()

    # sqlite3.Row objects support column-name access but are not JSON-serialisable,
    # so we convert each row to a plain dict here. This means callers (e.g. Flask
    # route handlers) can pass the result straight to jsonify() without extra work.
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
    } for job in job_results]  # List comprehension: a concise way to transform
                                # every item in job_results into a dict in one pass.

    return jobs_list


def get_stats(connection):
    """
    Collect four summary statistics from the database in a single function call.

    Each statistic is a separate SELECT query because they aggregate different
    tables and groupings — combining them into one query would require complex
    subqueries with no real benefit. The results are assembled into a single
    dict so callers receive everything they need in one return value.

    Queries run:
        1. Total job count (scalar integer).
        2. Most recently added jobs, ordered by time_stamp descending.
        3. Job count grouped by source site (shows which scraper is most productive).
        4. Most recent scrape sessions from scrape_runs, ordered by start_time descending.

    Args:
        connection: An open sqlite3 Connection.

    Returns:
        dict with keys:
            'total_jobs' (int),
            'recent_add' (list[dict]),
            'src_breakdown' (list[dict]),
            'scrape_breakdown' (list[dict])
    """
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM jobs_table")
    total_jobs = cursor.fetchone()
    # fetchone() returns a Row, not a plain integer. total_jobs[0] extracts
    # the count value; int() is an explicit cast for clarity and safety.

    cursor.execute(
        "SELECT job_title, company_name, time_stamp FROM jobs_table ORDER BY time_stamp DESC LIMIT ?",
        (LIMIT,)  # LIMIT from config caps how many recent jobs are returned.
                  # Note the trailing comma — (LIMIT,) makes this a tuple,
                  # which is what cursor.execute() expects for params.
    )
    recent_add = cursor.fetchall()
    recent_results = [{
        'job_title': added['job_title'],
        'company_name': added['company_name'],
        'time_stamp': added['time_stamp']
    } for added in recent_add]

    cursor.execute(
        # GROUP BY collapses all rows with the same source into one,
        # then COUNT(*) tallies how many jobs came from each source.
        # ORDER BY jobs_added DESC puts the most productive scraper first.
        "SELECT source, COUNT(*) AS jobs_added FROM jobs_table GROUP BY source ORDER BY jobs_added DESC"
    )
    src_breakdown = cursor.fetchall()
    src_results = [{
        'source': src['source'],
        'jobs_added': src['jobs_added']
    } for src in src_breakdown]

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

    # Bundle all four results into one dict so the caller only needs
    # one return value and one variable to work with.
    results = {
        "total_jobs": int(total_jobs[0]),
        "recent_add": recent_results,
        "src_breakdown": src_results,
        "scrape_breakdown": scrape_results
    }
    return results