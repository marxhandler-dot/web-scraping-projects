# =============================================================================
# scraper.py
# -----------------------------------------------------------------------------
# Scrapes python.org/jobs across N pages, persists new listings, and logs
# each run to scrape_runs. Designed to be resilient — per-page exceptions
# are caught and skipped rather than aborting the entire session.
# =============================================================================

import requests                      # Makes HTTP requests (like a browser fetching a webpage)
from bs4 import BeautifulSoup        # Parses raw HTML so we can search it like a document
from config import JOB_SOURCE        # A constant string identifying where jobs came from (e.g. "python.org")
from datetime import datetime        # Used to capture and format timestamps
from database import add_job, add_scrape_job  # Our own DB helper functions
import time                          # Used to measure how long the scrape takes


def scrape_jobs(connection, pages):
    """Scrape up to `pages` pages of python.org/jobs and persist results.

    Iterates through paginated job listings on python.org, extracts each
    job's title, company, location, and URL, then saves them to the database.
    Deduplication is handled downstream by add_job() via the UNIQUE constraint
    on job_url — this function just tracks new vs. existing counts.

    Args:
        connection: An open SQLite database connection passed in from the caller.
                    We don't open it here so the caller controls its lifecycle.
        pages (int): How many listing pages to scrape (e.g. 3 = pages 1, 2, 3).

    Returns:
        dict: A human-readable summary with keys 'total_jobs_found' and
              'new_jobs_added'. Example:
              {"total_jobs_found": "Total jobs found: 30", "new_jobs_added": "Number of new jobs: 5"}
    """

    # Telling the server we're a real browser prevents simple bot-blocking.
    # Without this header, some servers return a 403 Forbidden response.
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

    # The {} placeholder is filled in per page via .format(page_num) below.
    url = "https://www.python.org/jobs/?page={}"

    # These counters let us report on what actually changed in the database.
    new_jobs = 0
    existing_job = 0

    # Record the wall-clock time before we start, so we can compute total duration later.
    start_time = time.time()

    # range(1, pages + 1) gives [1, 2, ..., pages] — +1 because range's end is exclusive.
    for page_num in range(1, pages + 1):
        try:
            # .format(page_num) fills the {} in the URL string with the current page number.
            # verify=False skips SSL certificate validation — acceptable for a known public
            # site, but in production you'd want proper cert verification.
            response = requests.get(url.format(page_num), headers=headers, verify=False)

            # Explicitly set encoding so special characters (accents, etc.) don't get garbled.
            response.encoding = 'utf-8'

            # BeautifulSoup turns the raw HTML string into a searchable tree structure.
            # "lxml" is the underlying HTML parser — fast and lenient with messy markup.
            soup = BeautifulSoup(response.text, "lxml")

            # select_one() finds the FIRST element matching the CSS selector.
            # "ol.list-recent-jobs" means: an <ol> tag with the class "list-recent-jobs".
            jobs = soup.select_one("ol.list-recent-jobs")

            # .select() (without 'one') returns ALL matching elements as a list.
            # Here we grab every <li> inside that ordered list — each one is a job posting.
            jobs_list = jobs.select("li")

            for lists in jobs_list:
                # stripped_strings is a generator that yields each piece of visible text
                # inside an element, with whitespace stripped. We wrap it in list() so we
                # can index into it with [-2] and [-1].
                #
                # The .listing-company-name element contains two text nodes mixed together:
                #   index [-2] → job title  (second-to-last text node)
                #   index [-1] → company name (last text node)
                # This is fragile: if python.org ever changes their HTML structure, these
                # indices could silently return the wrong values.
                job_title = list(lists.select_one(".listing-company-name").stripped_strings)[-2]
                company_name = list(lists.select_one(".listing-company-name").stripped_strings)[-1]

                # .text returns all the text content inside the element as one string.
                location = lists.select_one(".listing-location").text

                # The href attribute contains a relative path like "/jobs/1234/".
                # We prepend the domain to make it a usable absolute URL.
                job_url = f"https://www.python.org{lists.select_one('.listing-company-name a')['href']}"

                # Tag this job with its source for filtering/reporting later.
                source = JOB_SOURCE

                # strftime formats a datetime object into a readable string.
                # "%m/%d/%y %I:%M %p" produces e.g. "06/05/26 02:30 PM".
                time_stamp = datetime.now().strftime("%m/%d/%y %I:%M %p")

                # "in x.lower()" checks if the substring "remote" exists anywhere in the
                # lowercased string — case-insensitive, so "Remote", "REMOTE" all match.
                # We check both fields because listings aren't consistent about placement.
                remote_flag = "remote" in location.lower() or "remote" in job_title.lower()

                # These fields only exist on individual job detail pages, not the listing page.
                # We'd need a second HTTP request per job to populate them — not done here.
                salary = None
                description = None

                # add_job() tries to INSERT this job into the DB.
                # It returns 1 if the row was newly inserted, 0 if it already existed
                # (the UNIQUE constraint on job_url prevents true duplicates).
                save_jobs = add_job(
                    connection, job_title, company_name, location,
                    salary, description, job_url, source, time_stamp, remote_flag
                )

                # Route the result to the right counter so our summary stays accurate.
                if save_jobs == 1:
                    new_jobs += 1
                else:
                    existing_job += 1

        except Exception as e:
            # Catching the broad Exception base class means ANY error on this page
            # (network timeout, missing HTML element, etc.) is logged but skipped.
            # This keeps a single bad page from stopping the entire scrape.
            print(f"Failed to scrape page {page_num}: {e}")
            continue  # Jump to the next iteration of the for loop

    # Capture end time now that all pages are processed.
    end_time = time.time()

    # datetime.fromtimestamp() converts a Unix epoch float (seconds since 1970)
    # back into a human-readable datetime string like "2026-06-05 14:30:00.123456".
    cleaned_start_time = str(datetime.fromtimestamp(start_time))

    # Total elapsed seconds as a float.
    completion_time = end_time - start_time

    # f"{value:.2f}" formats the float to exactly 2 decimal places, e.g. "3.47 seconds".
    cleaned_completion_time = f"{completion_time:.2f} seconds"

    total_jobs_found = new_jobs + existing_job

    # "Success" means we got data back — even if all jobs already existed in the DB.
    # "Failed" only fires if we found zero jobs across ALL pages (likely a site/network issue).
    if total_jobs_found > 0:
        status = "success"
    else:
        status = "failed"

    # Write an audit log entry for this scrape run — useful for monitoring over time.
    add_scrape_job(connection, source, total_jobs_found, new_jobs, cleaned_start_time, cleaned_completion_time, status)

    # Build the response dict that the API endpoint will pass back to the caller as JSON.
    final_results = {
        "total_jobs_found": f"Total jobs found: {total_jobs_found}",
        "new_jobs_added": f"Number of new jobs: {new_jobs}"
    }
    return final_results