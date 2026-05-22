# =============================================================================
# scraper.py
# -----------------------------------------------------------------------------
# This file is responsible for "scraping" — automatically visiting a website
# (python.org's job board) and collecting job listing data from its pages.
#
# Think of it like a robot that:
#   1. Opens a web page in the background
#   2. Reads through the HTML (the raw code that makes up a webpage)
#   3. Picks out the relevant details from each job listing
#   4. Saves those details to our database
#   5. Logs how the whole session went
#
# This file contains one main function: scrape_jobs()
# =============================================================================

import requests                          # Used to send web requests (like typing a URL into a browser)
from bs4 import BeautifulSoup            # "Beautiful Soup" — parses raw HTML into a navigable structure
                                         # Think of it as a tool that turns a wall of web code into
                                         # something you can search through by label/tag
from config import JOB_SOURCE            # The name of the source site (e.g., "python.org/jobs")
from datetime import datetime            # Used to get and format the current date and time
from database import add_job, add_scrape_job  # Our own database functions for saving jobs and logging runs
import time                              # Used to measure how long the scraping session takes


# =============================================================================
# FUNCTION: scrape_jobs
# -----------------------------------------------------------------------------
# Visits multiple pages of python.org's job board, extracts job details from
# each listing, saves new ones to the database, and logs the overall session.
#
# Parameters:
#   connection — an open database connection (created in database.py)
#   pages      — how many pages of job listings to scrape (e.g., 3 = pages 1, 2, 3)
#
# Returns: a summary dictionary with the total jobs found and how many were new
# =============================================================================
def scrape_jobs(connection, pages):

    # Browsers identify themselves to websites using a "User-Agent" string.
    # Some websites block requests that don't look like they're coming from a
    # real browser. This header makes our request look like it came from Chrome
    # on a Windows PC, reducing the chance of being blocked.
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

    # The URL template for each page of python.org's job board.
    # The {} is a placeholder — we'll swap it out for the actual page number (1, 2, 3...).
    url = "https://www.python.org/jobs/?page={}"

    # Counters to track results across all pages
    new_jobs = 0       # Jobs that were brand new and successfully saved to the database
    existing_job = 0   # Jobs we found but skipped because they were already in the database

    # Record the exact moment we started scraping (used later to calculate total duration)
    start_time = time.time()  # Returns a float like 1716278412.345 (seconds since Jan 1, 1970)

    # Loop through each page number from 1 up to (and including) the requested number of pages
    for page_num in range(1, pages + 1):
        try:
            # Send a GET request to the page (like loading it in a browser).
            # verify=False disables SSL certificate checking — useful if the site
            # has certificate issues, though it does reduce security slightly.
            response = requests.get(url.format(page_num), headers=headers, verify=False)

            # Tell the library to interpret the page's text as UTF-8 (a standard
            # text encoding that supports most characters and symbols worldwide)
            response.encoding = 'utf-8'

            # Parse the raw HTML text into a searchable structure using BeautifulSoup.
            # "lxml" is the underlying parsing engine — it's fast and widely used.
            soup = BeautifulSoup(response.text, "lxml")

            # Find the ordered list (<ol>) element on the page that holds all job listings.
            # CSS class "list-recent-jobs" is how we identify that specific element.
            jobs = soup.select_one("ol.list-recent-jobs")

            # Within that list, grab every individual list item (<li>) — each one is a job posting.
            jobs_list = jobs.select("li")

            # Loop through each job listing on this page
            for lists in jobs_list:

                # Extract the job title and company name.
                # Both are inside the same HTML element with class "listing-company-name".
                # stripped_strings yields all the visible text pieces inside that element,
                # stripped of extra whitespace. We convert to a list to index into it:
                #   [-2] = second-to-last piece = job title
                #   [-1] = last piece           = company name
                job_title = list(lists.select_one(".listing-company-name").stripped_strings)[-2]
                company_name = list(lists.select_one(".listing-company-name").stripped_strings)[-1]

                # Extract the job's location text from the element with class "listing-location"
                location = lists.select_one(".listing-location").text

                # Build the full URL to the job posting by combining the site's base URL
                # with the relative link (href) found inside the listing's anchor <a> tag.
                # e.g., "/jobs/12345/" becomes "https://www.python.org/jobs/12345/"
                job_url = f"https://www.python.org{lists.select_one('.listing-company-name a')['href']}"

                # Record which website this job came from (imported from config.py)
                source = JOB_SOURCE

                # Record the current date and time as a readable string.
                # e.g., "05/21/25 02:30 PM"
                time_stamp = datetime.now().strftime("%m/%d/%y %I:%M %p")

                # Determine if the job is remote by checking if the word "remote" appears
                # in either the location or the job title (case-insensitive check).
                # Returns True or False.
                remote_flag = "remote" in location.lower() or "remote" in job_title.lower()

                # Salary and description are not available on the listing page itself,
                # so we set them to None (empty/missing) for now.
                salary = None
                description = None

                # Try to save this job to the database.
                # add_job() returns 1 if it was newly added, or 0 if it already existed.
                save_jobs = add_job(
                    connection, job_title, company_name, location,
                    salary, description, job_url, source, time_stamp, remote_flag
                )

                # Update our counters based on whether the job was new or a duplicate
                if save_jobs == 1:
                    new_jobs += 1      # It was new — increment the new jobs counter
                else:
                    existing_job += 1  # It already existed — increment the duplicate counter

        except Exception as e:
            # If anything goes wrong on a particular page (network error, unexpected HTML
            # structure, etc.), print a message and move on to the next page instead of
            # crashing the entire program. This makes the scraper resilient to partial failures.
            print(f"Failed to scrape page {page_num}: {e}")
            continue  # Skip to the next iteration of the for loop

    # Record the time when scraping finished
    end_time = time.time()

    # Format the start time as a human-readable datetime string
    # e.g., "2025-05-21 14:30:00"
    cleaned_start_time = str(datetime.fromtimestamp(start_time))

    # Calculate total duration and format it to 2 decimal places
    # e.g., "4.73 seconds"
    completion_time = end_time - start_time
    cleaned_completion_time = f"{completion_time:.2f} seconds"

    # Total jobs encountered = new ones + ones already in the database
    total_jobs_found = new_jobs + existing_job

    # Determine if the scrape was successful.
    # If we found at least one job listing, consider it a success.
    # If we found nothing at all, something likely went wrong.
    if total_jobs_found > 0:
        status = "success"
    else:
        status = "failed"

    # Log this scraping session to the scrape_runs table in the database.
    # This creates a record of when it ran, how many jobs were found, and whether it succeeded.
    add_scrape_job(connection, source, total_jobs_found, new_jobs, cleaned_start_time, cleaned_completion_time, status)

    # Build and return a simple summary dictionary for display or logging purposes
    final_results = {
        "total_jobs_found": f"Total jobs found: {total_jobs_found}",
        "new_jobs_added": f"Number of new jobs: {new_jobs}"
    }
    return final_results