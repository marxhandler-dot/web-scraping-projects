# =============================================================================
# api.py
# -----------------------------------------------------------------------------
# This file is the "front door" of the application. It creates a web server
# using Flask — a lightweight Python framework for building web APIs and sites.
#
# Think of this file as a telephone switchboard:
#   - Each @app.route(...) defines a "phone extension" (a URL endpoint)
#   - When someone calls that extension (visits the URL or sends a request),
#     the function below it picks up and handles it
#
# The five endpoints defined here are:
#   GET  /                   — Serves the main webpage (the user interface)
#   POST /api/scrape         — Triggers a fresh scrape of the job board
#   GET  /api/jobs           — Searches and returns job listings as JSON
#   GET  /api/stats          — Returns database summary statistics as JSON
#   GET  /api/jobs/export    — Downloads job listings as a CSV spreadsheet file
#
# "JSON" is a standard data format used to send structured information between
# a server and a web browser — like a neatly labeled package of data.
# =============================================================================

from flask import Flask, jsonify, request, make_response, render_template
# Flask          — the web framework itself; used to create the app and define routes
# jsonify        — converts Python dictionaries/lists into a JSON response
# request        — gives access to data sent by the caller (e.g., URL parameters)
# make_response  — lets us build a custom HTTP response (used for the CSV download)
# render_template — serves an HTML file from the templates/ folder

from database import initialize_db, search_jobs, get_stats
# initialize_db  — opens (or creates) the database and returns a connection
# search_jobs    — queries the jobs table with optional filters
# get_stats      — returns summary statistics about the database

from scraper import scrape_jobs   # The function that visits python.org and collects job listings
from config import PAGES_TO_SCRAPE  # How many pages of the job board to scrape (set in config.py)

import csv   # Built-in Python library for reading and writing CSV (spreadsheet) files
import io    # Built-in library for working with in-memory data streams
             # (lets us build a file in memory without saving it to disk first)


# =============================================================================
# APP SETUP
# =============================================================================

# Create the Flask web application. __name__ tells Flask where to look for
# templates and static files (it uses the current file's directory as the root).
app = Flask(__name__)

# Initialize the database once when the app first starts up.
# This ensures the database file and tables exist before any requests come in.
# We close the connection immediately after — each route will open its own
# fresh connection when needed (a common pattern to avoid connection conflicts).
connection = initialize_db()
connection.close()


# =============================================================================
# ROUTE: Home Page
# GET /
# -----------------------------------------------------------------------------
# Serves the main HTML page of the application — the visual user interface
# that a person sees when they open the app in their browser.
#
# render_template looks for 'index.html' inside a folder called /templates/
# =============================================================================
@app.route("/")
def home():
    return render_template('index.html')


# =============================================================================
# ROUTE: Trigger a Scrape
# POST /api/scrape
# -----------------------------------------------------------------------------
# When called, this kicks off a fresh scraping session — visiting python.org's
# job board and saving any new listings to the database.
#
# Uses POST (not GET) because it performs an action that changes data,
# rather than just reading it. Think of POST as "do something" and GET as
# "give me something."
#
# Returns: JSON summary of how many jobs were found and added
#   e.g., {"total_jobs_found": "Total jobs found: 42", "new_jobs_added": "..."}
# =============================================================================
@app.route('/api/scrape', methods=['POST'])
def scraper():
    connection = initialize_db()                         # Open a database connection
    results = scrape_jobs(connection, PAGES_TO_SCRAPE)   # Run the scraper
    connection.close()                                   # Always close the connection when done
    return jsonify(results)                              # Send back the summary as JSON


# =============================================================================
# ROUTE: Search Jobs
# GET /api/jobs
# -----------------------------------------------------------------------------
# Returns a list of job listings from the database, optionally filtered by
# keyword, location, remote status, and result count.
#
# URL parameters (all optional — omit any you don't need):
#   ?keyword=engineer     — filter jobs whose title contains "engineer"
#   ?location=manila      — filter jobs whose location contains "manila"
#   ?remote=true          — only return remote jobs (default: false)
#   ?limit=10             — return at most 10 results
#
# Example full URL: /api/jobs?keyword=python&location=remote&limit=5
#
# Returns: a JSON array of matching job objects
# =============================================================================
@app.route('/api/jobs')
def locate_jobs():
    connection = initialize_db()

    # request.args.get() reads values from the URL query string (the ?key=value part).
    # If a parameter isn't present in the URL, it returns None by default.
    key_word = request.args.get('keyword')
    location = request.args.get('location')

    # For remote, we default to 'false' if not provided, then convert the string
    # "true"/"false" into an actual Python boolean (True/False).
    # e.g., "true".lower() == "true" → True; "false".lower() == "true" → False
    remote = request.args.get('remote', 'false').lower() == "true"

    # type=int tells Flask to automatically convert the value to an integer.
    # If 'limit' isn't in the URL, this returns None (no limit applied).
    limit = request.args.get('limit', type=int)

    results = search_jobs(connection, key_word, location, remote, limit)
    connection.close()
    return jsonify(results)


# =============================================================================
# ROUTE: Database Statistics
# GET /api/stats
# -----------------------------------------------------------------------------
# Returns a summary overview of the database — useful for a dashboard or
# status page. No parameters needed; always returns the full stats.
#
# Returns: JSON object with total job count, recent additions,
#          breakdown by source site, and recent scraping session history
# =============================================================================
@app.route('/api/stats')
def statistics():
    connection = initialize_db()
    results = get_stats(connection)
    connection.close()
    return jsonify(results)


# =============================================================================
# ROUTE: Export Jobs as CSV
# GET /api/jobs/export
# -----------------------------------------------------------------------------
# Works just like /api/jobs (same filters, same search logic), but instead of
# returning JSON, it packages the results into a downloadable CSV file —
# the kind you can open in Excel or Google Sheets.
#
# URL parameters (all optional, same as /api/jobs):
#   ?keyword=   ?location=   ?remote=true/false   ?limit=
#
# Returns: a .csv file download named "job_report.csv"
# =============================================================================
@app.route('/api/jobs/export')
def export_job():
    connection = initialize_db()

    # Read the same filter parameters as the /api/jobs route
    key_word = request.args.get('keyword')
    location = request.args.get('location')
    remote = request.args.get('remote', 'false').lower() == "true"
    limit = request.args.get('limit', type=int)

    # Run the search with those filters to get the matching jobs
    results = search_jobs(connection, key_word, location, remote, limit)

    # Define the column headers for the CSV file — these become the first row
    field_names = ['job_title', 'company_name', 'location', 'salary', 'description',
                   'job_url', 'source', 'time_stamp', 'remote_flag']

    # io.StringIO() creates an in-memory text buffer — like an invisible notepad
    # that we write the CSV content to, without ever saving a file to disk.
    output = io.StringIO()

    # DictWriter writes dictionaries as CSV rows. It knows which keys to use
    # and in what order based on field_names.
    writer = csv.DictWriter(output, fieldnames=field_names)

    writer.writeheader()   # Write the column header row first (e.g., "job_title,company_name,...")
    writer.writerows(results)  # Write one row per job in our results list

    connection.close()

    # Retrieve all the text we wrote to our in-memory notepad
    content = output.getvalue()

    # Build a custom HTTP response with that CSV content
    response = make_response(content)

    # Set headers that tell the browser: "this is a CSV file, download it"
    response.headers['Content-Type'] = 'text/csv'  # Declares the file type
    response.headers['Content-Disposition'] = 'attachment; filename=job_report.csv'
    # 'attachment' tells the browser to download rather than display it.
    # 'filename=job_report.csv' suggests what to name the saved file.

    return response


# =============================================================================
# ENTRY POINT
# -----------------------------------------------------------------------------
# This block only runs if you start the server directly by running:
#   python api.py
#
# It will NOT run if this file is imported by another module (e.g., during
# testing or when deployed via a production server like Gunicorn).
#
# debug=True enables Flask's auto-reloader (restarts the server when you save
# changes) and shows detailed error messages in the browser — useful during
# development, but should be set to False in production for security.
# =============================================================================
if __name__ == "__main__":
    app.run(debug=True)