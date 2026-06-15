# 🚀 Web Scraping & Browser Automation Portfolio

A comprehensive 20-day web scraping bootcamp covering HTTP requests, HTML parsing, multi-page scraping, browser automation, dynamic content handling, production-grade databases, REST APIs, and interactive full-stack web applications. This repository contains all projects and scripts built during my intensive learning journey.

## 📚 Learning Path Overview

### Week 1: Web Automation & Scraping Foundation
- **Day 1:** Setup & First HTTP Request
- **Day 2:** Working with APIs & Custom Headers
- **Day 3:** HTML Parsing with BeautifulSoup
- **Day 4:** Advanced CSS Selectors & Multi-Page Scraping
- **Day 5:** Data Storage & CSV / JSON Pipelines
- **Day 6-7:** MINI PROJECT 1 — Book Price Tracker

### Week 2: Selenium & Dynamic Web Automation 🔥
- **Day 8:** Browser Automation Basics (Selenium)
- **Day 9:** Interactions — Clicking, Typing, Forms
- **Day 10:** Wait Strategies & Dynamic Content
- **Day 11:** Context Switching — Alerts, Windows, Dropdowns
- **Day 12:** Headless Mode & Performance Optimization
- **Day 13-14:** MINI PROJECT 2 — Dynamic E-Commerce Price Monitor

### Week 3: Data Engineering & Full-Stack Services 🏗️
- **Day 15:** Database Integration with SQLite3
- **Day 16:** Building a REST API with Flask
- **Day 17-18:** CAPSTONE PROJECT — JobHarvest Full-Stack Job Aggregator

### Week 4: Cloud Deployment ☁️
- **Day 19-20:** Cloud Deployment — PostgreSQL Migration & Heroku

---

## 📁 Project Structure
```
web-scraping-portfolio/
├── day1-setup-first-request/
│   ├── first_request.py
│   └── handle_errors.py
│
├── day2-working-with-apis/
│   ├── weather_api.py
│   ├── quote_api.py
│   ├── quotes.txt
│   └── cities.txt
│
├── day3-introduction-to-beautifulsoup/
│   ├── finding_elements.py
│   ├── first_real_scrape.py
│   └── learn_html.py
│
├── day4-advanced-beautifulsoup/
│   ├── css_selectors.py
│   ├── multi_page_scraper.py
│   └── navigate_tree.py
│
├── day5-saving-data-csv/
│   ├── analyze_books.py
│   ├── books.csv
│   ├── books.json
│   ├── save_to_csv.py
│   └── save_to_json.py
│
├── day6-7-product-price-tracker/ (WEEK 1 MINI PROJECT)
│   ├── price_tracker.py
│   ├── analyze_prices.py
│   ├── deal_alerts.py
│   ├── scraped_books.csv
│   └── email_alerts.py
│
├── day8-selenium-setup/
│   ├── finding_elements_selenium.py
│   ├── first_browser.py
│   └── navigate_pages.py
│
├── day9-interacting-with-elements/
│   ├── challenge.py
│   ├── clicking_demo.py
│   ├── form_practice.py
│   └── typing_demo.py
│
├── day10-waiting-strategies/
│   ├── wait_types.py
│   ├── explicit_waits.py
│   ├── handle_loading.py
│   └── challenge.py
│
├── day11-advanced-interactions/
│   ├── alerts.py
│   ├── dropdowns.py
│   ├── multiple_windows.py
│   └── challenge.py
│
├── day12-headless-performance/
│   ├── fast_scrape.py
│   ├── fast_scrape.csv
│   ├── headless_demo.py
│   ├── performance_tips.py
│   └── screenshots.py
│
├── day13-14-dynamic-ecommerce-monitor/ (WEEK 2 MINI PROJECT) 🔥
│   ├── config.py
│   ├── products.json
│   ├── scraper.py
│   ├── monitor.py
│   ├── run_monitor.py
│   ├── price_history.csv
│   ├── README.md
│   └── alerts.csv
│
├── day15-database-integration/
│   ├── db_intro.py
│   ├── price_tracker_db.py
│   ├── test_price_drop.py
│   ├── scraper_with_database.py
│   ├── scraper.py
│   ├── products.json
│   ├── db_schema_design.py
│   └── config.py
│
├── day16-building-a-rest-api/
│   ├── api_with_db.py
│   ├── book_scraper.py
│   ├── config.py
│   ├── first-api.py
│   ├── price_tracker_db.py
│   ├── scraper_api.py
│   └── scraper.py
│
├── Days17-18-job-listings-aggregator JobHarvest/ (CAPSTONE PROJECT) 🚀
│   ├── config.py
│   ├── database.py
│   ├── scraper.py
│   ├── api.py
│   ├── README.md
│   ├── static/
│   │   └── style.css
│   └── templates/
│       └── index.html
│
└── Days19-20-cloud-deployment-heroku/ (WEEK 4 PROJECT) ☁️
    ├── config.py
    ├── database.py
    ├── scraper.py
    ├── api.py
    ├── scheduled_scraper.py
    ├── Procfile
    ├── requirements.txt
    ├── runtime.txt
    ├── .gitignore
    ├── README.md
    ├── static/
    │   └── style.css
    └── templates/
        └── index.html
```

---

## 🎯 Featured Projects

### Week 1: Book Price Tracker (Days 6-7)

**What It Does:**
A complete automated system that scrapes book data, analyzes pricing trends, and generates deal alerts using BeautifulSoup for static HTML. Upgraded with production-ready validation and modular architecture.

**Key Features:**
- Multi-page web scraping (auto-pagination)
- Price & rating analysis
- Deal detection algorithm
- Automated daily reports & CSV export
- Schema-based validation (catches bad data at boundaries)
- Modular, reusable functions (DRY principle)
- Professional error handling (graceful degradation)

**Architecture:**
```
price_tracker.py    → Scrapes & validates before saving
    ↓
analyze_prices.py   → Loads, validates & analyzes (reusable functions)
    ↓
deal_alerts.py      → Generates reports & email alerts
```

**Quick Start:**
```bash
cd day6-7-product-price-tracker
pip install requests beautifulsoup4 lxml
python price_tracker.py      # Scrape data
python analyze_prices.py     # Analyze deals
python deal_alerts.py        # Generate report
```

**Code Quality Highlights:**
- ✅ DRY Principle — single-pass loop replaces triple traversal
- ✅ Fail Fast — errors caught at data boundaries with clear messages
- ✅ SRP applied — `find_deals()` computes, display presents
- ✅ No code duplication — functions reused across modules
- ✅ Production-ready — handles corrupted data without crashing

---

### Week 2: Dynamic Price Monitor (Days 13-14) 🔥

**What It Does:**
A production-ready monitoring system using Selenium for JavaScript-heavy websites. Tracks prices over time, detects significant drops, and generates real-time alerts with emoji support!

**Key Features:**
- Headless browser automation (Selenium)
- Dynamic content scraping (JavaScript sites)
- Historical price tracking (CSV)
- Percentage-based drop detection (configurable threshold)
- Loose-coupled design — scraper payload expandable without interface breakage
- Multi-module architecture (5 files), UTF-8 emoji support

**Architecture:**
```
config.py       → Centralized configuration
products.json   → Flexible product catalog
scraper.py      → Headless Chrome data collection
    ↓
monitor.py      → Price comparison & alert engine
    ↓
run_monitor.py  → Pipeline orchestration (cron-style loop)
```

**Quick Start:**
```bash
cd day13-14-dynamic-ecommerce-monitor
pip install selenium
python run_monitor.py
```

**Output Example:**
```
🔍 Scraping 3 products...
✅ Scraped 3 products successfully

📊 Monitoring prices...
🔔 PRICE DROP! A Light in the Attic dropped from £60.77 to £51.77 (14.8% decrease)

💾 Alert saved to: alerts.csv
📈 Historical data updated: price_history.csv
```

---

### Week 3: JobHarvest — Full-Stack Job Aggregator (Days 17-18) 🚀

**What It Does:**
A complete full-stack web application with an automated scraping backend, a RESTful API data layer, and an interactive JavaScript-powered frontend dashboard — no page reloads.

**Key Features:**
- BeautifulSoup scraper with deduplication (only new listings inserted)
- Search filtering endpoint (`/api/jobs/search?q=`)
- Live CSV export stream (`/api/jobs/export`)
- Async JavaScript `fetch()` UI — real-time DOM updates without Jinja2
- Responsive HTML5 dashboard with CSS variables

**Architecture:**
```
[ Python.org Live Jobs Registry ]
        │  (Extraction Engine)
        ▼
  [ scraper.py ]
        │  (SQLite3 Normalized Schema)
        ▼
  [ database.py ]
        │  (Flask REST API)
        ▼
  [ api.py ]  ──► /api/jobs, /api/jobs/search, /api/jobs/export
        │
        ▼  (Async JS fetch())
  [ index.html Dashboard ]
```

**Quick Start:**
```bash
cd days17-18-job-listings-aggregator
pip install flask beautifulsoup4 requests
python scraper.py    # Populate database
python api.py        # Start Flask server → http://localhost:5000
```

---

### Week 4: JobHarvest — Cloud Deployment on Heroku (Days 19-20) ☁️

**What It Does:**
A production deployment of the JobHarvest full-stack application on Heroku — including a complete SQLite3 → PostgreSQL database migration, environment variable configuration, a `/health` monitoring endpoint, and fully automated hourly scraping via Heroku Scheduler.

**Key Features:**
- Full SQLite3 → PostgreSQL migration (`psycopg2-binary`, `RealDictCursor`, `TIMESTAMPTZ` columns)
- Heroku Postgres addon with automatic `DATABASE_URL` provisioning
- Production WSGI server via `gunicorn` (replaces Flask's dev server)
- `/health` endpoint returning live app status, database connection status, and server timestamp
- Environment variables for tuneable config (`PAGES_TO_SCRAPE`, `LIMIT`) via Heroku Config Vars
- `scheduled_scraper.py` — lightweight standalone script for cron-style automation via Heroku Scheduler
- Clean dedicated GitHub repo with `Procfile`, `requirements.txt`, `runtime.txt`, and `.gitignore` at root

**Architecture:**
```
[ PostgreSQL on Heroku Postgres Addon ]
        │  (DATABASE_URL env var)
        ▼
  [ database.py — psycopg2 ]
        │  (Flask REST API)
        ▼
  [ api.py + /health endpoint ] ──► gunicorn (production WSGI)
        │
        ▼  (Async JS fetch())
  [ index.html Dashboard ]

  [ Heroku Scheduler — every hour ]
        │
        ▼
  [ scheduled_scraper.py ]
```

**Quick Start:**
```bash
cd Days19-20-cloud-deployment-heroku
pip install -r requirements.txt
# Set DATABASE_URL, PAGES_TO_SCRAPE, LIMIT as environment variables or in Heroku Config Vars
python scraper.py      # Populate database locally (requires local PostgreSQL)
gunicorn api:app       # Start production server → http://localhost:8000
```

**Code Quality Highlights:**
- ✅ Single file changed for full DB migration (`database.py`) — separation of concerns paid off
- ✅ No secrets in source code — `DATABASE_URL` read from environment at runtime
- ✅ `ON CONFLICT (job_url) DO NOTHING` deduplication confirmed working in live production runs
- ✅ Boot-safe startup — no module-level DB calls that could crash gunicorn workers
- ✅ `TIMESTAMPTZ` columns — timezone-aware timestamps for accurate production monitoring

---

## 📖 Week 1: BeautifulSoup Foundation

### Day 1: Setup & First Request
**Skills Learned:** Virtual environments, HTTP requests, semantic error handling

**Projects:**
- `handle_errors.py` — Explicit `Timeout` / `HTTPError` exceptions with `try/except/else` flows

**Breakthrough:** Enforced strict network timeouts (`timeout=1`) to prevent infinite script hangs 💡

**Key Concepts:** `requests.get()`, status codes, `requests.exceptions`, timeout handling

**Debugging Win:** *The Forgotten Save* — Two files returned identical terminal logs. Root cause: `Ctrl+S` was never pressed; the shell was running the previous unsaved buffer. Classic lesson learned early.

---

### Day 2: Working with APIs & Headers
**Skills Learned:** Custom headers, `.env` secrets, multiple API integrations, file I/O

**Projects:**
- `weather_api.py` — Fetch live weather data for multiple cities via OpenWeatherMap
- `quote_api.py` — Daily quote fetcher with file output via ZenQuotes

**Key Concepts:** `User-Agent` spoofing, `python-dotenv`, `os.getenv()`, numbered menu patterns

**Debugging Wins:**
- *The Disconnected Venv* — `os.getenv()` returned `None`; traced to missing `python-dotenv` in the active venv + wrong VS Code interpreter path.
- *The Ivory Coast Logic Bug* — Typing `"done"` to exit a loop accidentally triggered an API call for *Done, Ivory Coast*. Fixed by refactoring to a numbered menu.

---

### Day 3: Introduction to BeautifulSoup
**Skills Learned:** HTML parsing, `find()` / `find_all()`, class attribute slicing

**Projects:**
- `learn_html.py` — Parse and explore HTML structure
- `finding_elements.py` — Practice `.find()` and `.find_all()` patterns
- `first_real_scrape.py` — Scrape books from a live sandbox site

**Achievement:** Scraped 20 books with titles, prices, and ratings! 🎉

**Key Concepts:** `BeautifulSoup(html, "lxml")`, CSS class arrays, tree traversal

**Debugging Wins:**
- *Corporate Firewall Blocks* — Target site `[WinError 10060]` blocked by workplace proxy. Pivoted to `books.toscrape.com`.
- *The Expired Certificate Crisis* — SSL certificates on the sandbox expired mid-session. Patched with `verify=False` while documenting the long-term risk.

---

### Day 4: Advanced BeautifulSoup & CSS Selectors
**Skills Learned:** CSS selectors, `.select()` / `.select_one()`, pagination, multi-page scraping

**Projects:**
- `css_selectors.py` — Master declarative `.select()` syntax
- `navigate_tree.py` — Structural child and descendant mapping
- `multi_page_scraper.py` — **Automatically scraped 1,000 books across 50 pages!** 🚀

**Breakthrough:** Built a paginator using `urllib.parse.urljoin` to follow `li.next a` links across all 50 pages with polite `time.sleep(1)` delays!

**Key Concepts:** `div.product_price > p.price_color`, descendant selectors, `urljoin`, polite crawling

**Debugging Win:** *The Broken Currency Character* — Outputs showed `Â£` instead of `£`. Fixed by setting `response.encoding = 'utf-8'` immediately after the request.

---

### Day 5: Saving Data — CSV & JSON
**Skills Learned:** `csv.DictWriter`, JSON serialization, data cleaning, statistical analysis

**Projects:**
- `save_to_csv.py` — Export scraped data to flat files with `scraped_date` timestamps
- `save_to_json.py` — JSON serialization with structured output
- `analyze_books.py` — Load, clean (`.strip("£")`), and run statistical calculations

**Key Insight:** Separation of concerns — data collection and persistence are independent tasks! 💡

**Debugging Wins:**
- *Invalid Multi-Class Selectors* — `p.instock availability` threw `AttributeError`. Lesson: spaces mean descendants. Correct syntax is `p.instock.availability`.
- *The Excel Phantom Encoding Error* — `Â£` appeared only in Excel, not in text editors. Cause: Excel's default CSV encoding assumption. Data was correct all along.

---

### Day 6-7: MINI PROJECT 1 — Book Price Tracker

**The Pipeline:** `price_tracker.py` → `analyze_prices.py` → `deal_alerts.py` → `email_alerts.py`

**Results:**
- ✅ 60+ books scraped and analyzed
- ✅ Multi-page pagination working
- ✅ Deal detection (price + rating threshold)
- ✅ Automated email alerts via `smtplib` over SSL (Port 465)
- ✅ Professional modular architecture

**Refactoring Triumph:**
- ♻️ *DRY Principle* — Replaced three separate array traversals with one unified single-pass loop
- ✅ SRP applied — `find_deals()` computes, display functions present
- 🛡️ Graceful degradation — isolated per-item exceptions prevent full pipeline crashes

**Debugging Win:** *The Virtual Environment Path Nightmare* — A new terminal broke all imports. Root cause: `pyvenv.cfg` pointed to a deleted path (`C:\Users\...\MYDOCUMENTS`). Manually repaired the config file to restore the workspace.

---

## 📖 Week 2: Selenium Mastery

### Day 8: Browser Automation Basics
**Skills Learned:** Selenium WebDriver setup, DOM locators, dynamic content extraction

**Projects:**
- `first_browser.py` — First automated Chrome browser control
- `navigate_pages.py` — Multi-site navigation
- `finding_elements_selenium.py` — Element location strategies (`By.NAME`, `By.LINK_TEXT`, `By.CLASS_NAME`, `By.CSS_SELECTOR`)

**Breakthrough:** Watched Chrome open and navigate itself automatically! 🤯

**Key Concepts:** `webdriver.Chrome()`, `find_element()`, `find_elements()`, `By` strategies, child element selection inside loops

**Debugging Win:** *The Automated Driver Crash* — `ChromeDriverManager().install()` threw `SessionNotCreatedException` due to binary path conflicts. Fixed by switching to Selenium 4's native zero-dependency `webdriver.Chrome()` call.

---

### Day 9: Interacting with Elements
**Skills Learned:** Clicking, typing, form submission, keyboard simulation

**Projects:**
- `clicking_demo.py` — Button interactions including non-ID/class elements via `[onclick="..."]` attributes
- `typing_demo.py` — Keyboard simulation with `Keys.ENTER`
- `form_practice.py` — **Automated a complete login flow!** ✅
- `challenge.py` — Search-and-extract automation

**Breakthrough:** Logged into a restricted website automatically and confirmed access! 🎉

**Key Concepts:** `.send_keys()`, `Keys.ENTER`, form automation, unique HTML action attributes

---

### Day 10: Wait Strategies & Dynamic Content
**Skills Learned:** Implicit waits, explicit waits, infinite scroll, async timing

**Projects:**
- `wait_types.py` — Compared implicit, explicit, and `time.sleep` waits
- `explicit_waits.py` — Mastered 5 `expected_conditions` patterns
- `handle_loading.py` — Waited for loading spinners to disappear
- `challenge.py` — Infinite scroll via `driver.execute_script('window.scrollBy(0, 500)')`

**Breakthrough:** Understood the wait condition hierarchy: *presence < visibility < clickable* 💡

**Key Concepts:** `driver.implicitly_wait()`, `WebDriverWait`, `EC.presence_of_element_located`, `EC.visibility_of`, `EC.element_to_be_clickable`, JavaScript injection

**Debugging Win:** *The Ghost Button Selector* — `TimeoutException` kept firing on an explicit wait. DOM audit revealed the locator was targeting the wrapper (`div#start`) instead of the nested button (`div#start > button`).

---

### Day 11: Dropdowns, Alerts, and Advanced Interactions
**Skills Learned:** Context switching, alert handling, window management, dropdown control

**Projects:**
- `dropdowns.py` — Selenium `Select` class for native dropdown elements
- `alerts.py` — Handled all 3 alert types: simple, confirm, prompt
- `multiple_windows.py` — Switched between browser windows via window handles
- `challenge.py` — Multi-step sequential interactions across dynamic data tables

**Breakthrough:** Realized context switching is ONE unified concept across alerts, windows, and frames! 🎯

**Key Concepts:** `Select`, `.select_by_visible_text()`, `driver.switch_to.alert`, `.accept()`, window handles, `driver.switch_to`

---

### Day 12: Headless Mode & Performance
**Skills Learned:** Headless browsers, performance optimization, visual debugging

**Projects:**
- `headless_demo.py` — First invisible browser session
- `performance_tips.csv` — Benchmarked optimization techniques
- `screenshots.py` — Automatic failure screenshots via `driver.save_screenshot()`
- `fast_scrape.py` — **Production-speed scraper** ⚡

**Breakthrough:** Scraped data with no browser window visible — production-server ready! 🚀

**Optimizations Applied:**
- `--headless=new` — 20-30% faster
- Image blocking — 40-50% faster
- `--window-size=1200,700` — fixes responsive breakpoints in headless runs
- `--disable-gpu` — Windows stability fix

**Key Concepts:** `Options()`, `--headless=new`, `--disable-gpu`, `time.time()` benchmarking, screenshot diagnostics

---

### Day 13-14: MINI PROJECT 2 — Dynamic E-Commerce Price Monitor 🔥

**The Complete Pipeline:**
1. **`config.py`** — Centralized configuration constants
2. **`products.json`** — Flexible product catalog (easily add/remove)
3. **`scraper.py`** — Headless Chrome data collection engine
4. **`monitor.py`** — Intelligence system with 5 functions:
   - `save_to_history()` — Append to CSV with timestamps
   - `get_last_price()` — Retrieve previous price from history
   - `check_price_drop()` — Detect threshold violations
   - `generate_alert()` — Format alerts with emojis
   - `monitor_prices()` — Main pipeline orchestrator
5. **`run_monitor.py`** — Cron-style loop automation

**Breakthrough Moments:**
- Watching the full end-to-end pipeline execute 🎉
- Alert system detecting a real 14.8% price drop 🔔
- Opening alerts file with emoji formatting 📱
- Understanding loose-coupling: pass full entity dicts, not individual fields 🏗️

**Technical Achievements:**
- ✅ 5-module architecture, clean separation of concerns
- ✅ Config-driven — no hardcoded values
- ✅ JSON catalog — scalable to unlimited products
- ✅ CSV historical tracking (Excel-compatible)
- ✅ Real-time alerts with emoji support + UTF-8 throughout
- ✅ Headless Chrome — server deployable

---

## 📖 Week 3: Data Engineering & Full-Stack Services

### Day 15: Database Integration
**Skills Learned:** SQLite3, relational schema design, FOREIGN KEYS, JOIN queries, unit testing

**Projects:**
- `db_intro.py` — SQLite3 basics and connection management
- `db_schema_design.py` — Normalized relational schema blueprint
- `scraper_with_database.py` — Scraper that writes directly to SQLite
- `price_tracker_db.py` — Full price tracking with DB persistence
- `test_price_drop.py` — Independent unit test with mock data

**Breakthrough:** Replaced CSV flat files with a relational database — queries are instant, data is safe! 🗄️

**Database Schema:**
```
┌──────────────────────────┐         ┌───────────────────────────┐
│      products            │         │      price_history        │
├──────────────────────────┤         ├───────────────────────────┤
│ PK │ id (INTEGER)        │◄──┐     │ PK │ id (INTEGER)         │
│    │ product_name (TEXT) │   └──── │ FK │ product_id (INTEGER) │
│    │ url (TEXT)          │         │    │ price (REAL)         │
└──────────────────────────┘         │    │ time_stamp (TEXT)    │
                                     └───────────────────────────┘
```

**Key Concepts:** `sqlite3.connect()`, `CREATE TABLE`, `FOREIGN KEY ... ON DELETE CASCADE`, `JOIN ... ON`, `INSERT OR IGNORE`, mock data unit testing

---

### Day 16: Building a REST API
**Skills Learned:** Flask, JSON serialization, parameterized routes, SQL aggregation in API endpoints

**Projects:**
- `first-api.py` — First Flask application with `@app.route()` entry points
- `scraper_api.py` — Scraper results served via Flask endpoints
- `api_with_db.py` — Full DB-backed API with dynamic routes and stats
- `book_scraper.py` — Live scraper feeding the API

**Breakthrough:** Turned a local scraper into a machine-to-machine HTTP microservice! 🌐

**Key Concepts:** `Flask`, `@app.route()`, `jsonify`, `/api/books/<int:id>`, `404` error responses, `COUNT`, `AVG`, `MIN`, `MAX` inside `/api/stats`

---

### Day 17-18: CAPSTONE — JobHarvest Full-Stack Job Aggregator 🚀

**What It Does:**
A full-stack web application featuring an automated scraping backend, a REST API data layer, and an async JavaScript-powered frontend dashboard. No page reloads, no Jinja2 dependency for live data.

**Key Features:**
- BeautifulSoup parser with state-tracking deduplication (only new listings inserted)
- Search filtering route (`/api/jobs/search?q=`)
- Live CSV export stream (`/api/jobs/export`)
- Native `fetch()` API for async DOM updates
- Responsive HTML5 + CSS variables dashboard

**Breakthrough Moments:**
- Separating Jinja2 rendering from live async data — cleaner UX, no full reloads 🎯
- Search filtering working in real-time as you type ⚡
- CSV export button streaming a live download 📥

**Technical Achievements:**
- ✅ Deduplication algorithm — zero duplicate DB rows
- ✅ Full REST API with search + export endpoints
- ✅ Pure JS `fetch()` client — framework-free, lightweight
- ✅ CSS variables for theming consistency
- ✅ Error catching on async requests with graceful UI fallback

---

## 📖 Week 4: Cloud Deployment

### Day 19-20: Cloud Deployment — PostgreSQL Migration & Heroku ☁️

**What It Does:**
A production deployment of the JobHarvest full-stack application on Heroku, including a full database migration from SQLite3 to PostgreSQL, environment variable configuration, a `/health` monitoring endpoint, and automated scheduled scraping via Heroku Scheduler.

**Key Features:**
- SQLite3 → PostgreSQL migration (`psycopg2-binary`, `RealDictCursor`, `TIMESTAMPTZ` columns)
- Heroku Postgres addon with automatic `DATABASE_URL` provisioning
- Production WSGI server via `gunicorn` (replaces Flask's dev server)
- Environment variables for tuneable config (`PAGES_TO_SCRAPE`, `LIMIT`) via Heroku Config Vars
- `/health` endpoint returning live application status, database connection status, and server timestamp
- `scheduled_scraper.py` — lightweight standalone script for cron-style automation via Heroku Scheduler
- Dedicated GitHub repo with clean `requirements.txt`, `Procfile`, `runtime.txt`, and `.gitignore`

**Architecture:**
```
[ PostgreSQL on Heroku Postgres Addon ]
        │  (DATABASE_URL env var)
        ▼
  [ database.py — psycopg2 ]
        │  (Flask REST API)
        ▼
  [ api.py + /health endpoint ] ──► gunicorn (production WSGI)
        │
        ▼
  [ index.html Dashboard ]

  [ Heroku Scheduler ]
        │  (hourly cron)
        ▼
  [ scheduled_scraper.py ]
```

**Deployment Files Added:**
```
Procfile            → web: gunicorn api:app
requirements.txt    → 19 pinned dependencies (flask, gunicorn, psycopg2-binary, etc.)
runtime.txt         → python-3.13.3
.gitignore          → venv/, __pycache__/, jobs.db
scheduled_scraper.py → standalone script for Heroku Scheduler automation
```

**Key Migration Changes (`database.py`):**
- `import sqlite3` → `import psycopg2` + `from psycopg2 import extras`
- `sqlite3.connect(DB_FILENAME)` → `psycopg2.connect(DATABASE_URL)` (read from env)
- `postgres://` → `postgresql://` prefix fix (Heroku quirk)
- `INTEGER PRIMARY KEY AUTOINCREMENT` → `SERIAL PRIMARY KEY`
- `INSERT OR IGNORE INTO` → `ON CONFLICT (job_url) DO NOTHING`
- `?` placeholders → `%s` placeholders
- `sqlite3.Row` → `psycopg2.extras.RealDictCursor` (per-cursor)
- `REAL` timestamp columns → `TIMESTAMPTZ`
- `total_jobs[0]` → `total_jobs['count']` (dict-style row access)

**Breakthrough Moments:**
- Watching the full PostgreSQL-backed app serve live data on a public Heroku URL 🎉
- Heroku Scheduler spinning up a one-off dyno and printing `"Your scheduled scraper has run successfully!"` in the live logs 🔔
- `new_jobs_added: 0` on a repeat scheduled run — confirming `ON CONFLICT (job_url) DO NOTHING` deduplication working correctly in production 🛡️
- Removing `verify=False` once the code moved off the company laptop — cleaner, production-appropriate code ✅

**Technical Achievements:**
- ✅ Full SQLite3 → PostgreSQL migration — single file changed (`database.py`) thanks to separation of concerns
- ✅ Production WSGI server (`gunicorn`) replacing Flask dev server
- ✅ Heroku Postgres addon — ephemeral filesystem problem solved
- ✅ Environment variables for all tuneable config — no secrets in source code
- ✅ `/health` endpoint — live application and database status monitoring
- ✅ Automated hourly scraping via Heroku Scheduler + `scheduled_scraper.py`
- ✅ Clean dedicated GitHub repo — only project files at repo root, `__pycache__` untracked

**Debugging Wins:**
- *The Ephemeral Filesystem Problem* — Identified why SQLite can't be used on Heroku (file deleted on every restart/redeploy) and migrated to Heroku Postgres.
- *The `postgres://` Quirk* — Heroku sets `DATABASE_URL` with a `postgres://` prefix; fixed with `.replace("postgres://", "postgresql://", 1)` at runtime.
- *The Missing `psycopg2.extras` Import* — `import psycopg2` alone doesn't expose the `extras` submodule; fixed with `from psycopg2 import extras`.
- *The Wrong Git Root* — First push uploaded the entire parent portfolio folder because `git init` hadn't been run inside the project subfolder; fixed with `git rev-parse --show-toplevel`, repo deletion, and a fresh `git init` in the correct directory.
- *The `__pycache__` `.gitignore` Typo* — `__pychache__/` (misspelled) let compiled `.pyc` files get committed; fixed with a typo correction plus `git rm -r --cached __pycache__/`.
- *Boot Crash / Worker Failed to Boot* — Module-level `initialize_db()` call at app startup crashed gunicorn before any request was served; removed since every route handler already calls it independently.
- *H14 — No Web Processes Running* — Web dyno was toggled off in the Resources tab; re-enabled to restore traffic.
- *TIMESTAMPTZ Mismatch* — `scrape_runs.start_time` and `completion_time` were `REAL` columns receiving ISO timestamp strings; corrected schema to `TIMESTAMPTZ` and updated `scraper.py` to use `datetime.now()` throughout.

**Key Concepts:** `psycopg2`, `RealDictCursor`, `DATABASE_URL`, `os.environ.get()`, `SERIAL PRIMARY KEY`, `ON CONFLICT ... DO NOTHING`, `TIMESTAMPTZ`, `gunicorn`, `Procfile`, `runtime.txt`, `Heroku Config Vars`, `Heroku Scheduler`, `git rm -r --cached`, `if __name__ == "__main__":`, YAGNI

### Week 1 Stack
- **Python 3.x** — Core programming language
- **Requests** — HTTP library for web requests
- **BeautifulSoup4** — HTML/XML parsing and navigation
- **lxml** — Fast XML/HTML parser
- **csv / json** — Data export and import modules
- **smtplib** — Email delivery over SSL

### Week 2 Stack (Added)
- **Selenium** — Browser automation and dynamic content
- **ChromeDriver** — Chrome browser control (Selenium 4 native)
- **WebDriverWait** — Explicit wait conditions
- **Expected Conditions** — Pre-built wait condition library
- **Chrome Options** — Browser configuration (headless, GPU, viewport)
- **Keys class** — Keyboard simulation

### Week 3 Stack (Added)
- **SQLite3** — Embedded relational database engine
- **Flask** — Python microservices web framework
- **Pathlib** — Cross-platform filesystem path management
- **os / dotenv** — Environment configuration management

### Week 4 Stack (Added)
- **PostgreSQL** — Production-grade relational database (via Heroku Postgres addon)
- **psycopg2-binary** — Python driver for PostgreSQL (`RealDictCursor`, `%s` placeholders)
- **gunicorn** — Production WSGI server replacing Flask's built-in dev server
- **Heroku** — Cloud platform for app and database hosting
- **Heroku Scheduler** — Cron-style automated task scheduling (one-off dynos)
- **Git** — Version control for deployment pipeline (dedicated repo, clean root)

---

## 💡 Key Skills Developed

### Week 1: Foundation Skills
- ✅ Static HTML scraping (BeautifulSoup)
- ✅ Multi-page auto-pagination
- ✅ Data extraction and cleaning
- ✅ CSV / JSON operations
- ✅ Statistical analysis
- ✅ Modular code architecture (DRY, SRP)

### Week 2: Automation Skills
- ✅ Browser automation (Selenium WebDriver)
- ✅ Dynamic content scraping (JavaScript sites)
- ✅ Form automation and login flows
- ✅ Wait strategies (implicit, explicit, condition-based)
- ✅ Context switching (alerts, windows, dropdowns)
- ✅ Headless mode for server deployment
- ✅ Performance optimization (40-50% faster)
- ✅ Screenshot-based failure diagnostics
- ✅ Multi-module system architecture

### Week 3: Engineering Skills
- ✅ Relational database design (SQLite3)
- ✅ FOREIGN KEY constraints and JOIN queries
- ✅ Database unit testing with mock data
- ✅ REST API development (Flask)
- ✅ Dynamic parameterized routes with proper HTTP errors
- ✅ SQL aggregation inside API endpoints
- ✅ Full-stack integration (scraper → DB → API → frontend)
- ✅ Async JavaScript with `fetch()` API

### Week 4: Deployment & Production Skills
- ✅ Cloud deployment on Heroku (Procfile, runtime.txt, requirements.txt)
- ✅ SQLite3 → PostgreSQL database migration (psycopg2, RealDictCursor, TIMESTAMPTZ)
- ✅ Environment variables for secrets and tuneable config (`os.environ.get()`, Heroku Config Vars)
- ✅ Production WSGI server setup (gunicorn)
- ✅ Health check endpoint design and implementation
- ✅ Automated scheduled scraping (Heroku Scheduler + standalone script)
- ✅ Git repository management for deployment (clean root, `.gitignore`, `git rm -r --cached`)
- ✅ Live production debugging (Heroku logs, H14 errors, boot crashes, type mismatches)

### Professional Skills
- ✅ Systematic debugging (reading error messages, `print` tracing)
- ✅ Independent research (Googling effectively)
- ✅ Breaking complex problems into small steps
- ✅ Clean code with comprehensive comments
- ✅ Professional documentation
- ✅ Git version control
- ✅ Secure credential management (`.env`, `.gitignore`)

---

## 📊 Complete Statistics

### Week 1 Stats
- **Scripts Built:** 10+
- **Books Scraped:** 1,000+ (static sites, 50 pages)
- **Functions Created:** 15+
- **Bugs Debugged:** 8+

### Week 2 Stats
- **Scripts Built:** 15+
- **Modules in Mini Project:** 5
- **Browser Sessions Run:** 100+
- **Forms Automated:** 3+
- **Wait Conditions Mastered:** 5
- **Books Scraped:** 200+ (dynamic headless)
- **Performance Improvement:** 40-50% faster

### Week 3 Stats
- **Scripts Built:** 12+
- **API Endpoints Built:** 6+
- **DB Tables Designed:** 3+
- **Full-Stack Features Delivered:** 4

### Week 4 Stats
- **Sessions Completed:** 5
- **Bugs Debugged Live in Production:** 8+
- **Files Migrated (SQLite → PostgreSQL):** 1 (`database.py`)
- **Deployment Files Created:** 4 (`Procfile`, `requirements.txt`, `runtime.txt`, `.gitignore`)
- **New Scripts Added:** 1 (`scheduled_scraper.py`)
- **Endpoints Added:** 1 (`/health`)

### Combined Total
- **Total Days:** 20
- **Total Projects:** 35+ scripts + 4 portfolio projects
- **Total Books Scraped:** 1,200+
- **Bugs Debugged:** 33+
- **Confidence Level:** MAXIMUM! 🔥

---

## 🔥 Breakthrough Moments

### Week 1
- Day 3: "Every website is now just HTML I can parse!"
- Day 4: "I automated 50 pages — 1,000 books with one script!"
- Day 7: "I built a REAL product that sends emails from scratch!"

### Week 2
- Day 8: "The browser opened itself — MIND BLOWN!"
- Day 9: "I logged into a website automatically!"
- Day 10: "I finally understand waits — and infinite scroll!"
- Day 12: "Headless mode is production-ready!"
- Day 14: "I built a monitoring SYSTEM, not just a script!"

### Week 3
- Day 15: "My scraper now writes to a real relational database!"
- Day 16: "My scraper is now a microservice API!"
- Day 18: "I built a complete full-stack application from scratch!"

### Week 4
- Day 19-20: "My app is live on the internet — with a real PostgreSQL database!"
- Day 19-20: "Heroku Scheduler ran my scraper automatically while I wasn't even watching!"
- Day 19-20: "Zero duplicate inserts on a repeated live run — deduplication confirmed in production!"

---

## 🚀 What I Can Now Build

### Static Scraping (BeautifulSoup)
- ✅ Multi-page data collectors
- ✅ Price comparison tools
- ✅ Content aggregators
- ✅ Data analysis pipelines

### Dynamic Automation (Selenium)
- ✅ Login automation systems
- ✅ Form filling bots
- ✅ JavaScript-heavy site scrapers
- ✅ Price monitoring systems
- ✅ Browser-based testing tools
- ✅ Infinite scroll scrapers
- ✅ Production-ready headless scrapers

### Full-Stack Services (Flask + SQLite3)
- ✅ REST API backends for scraped data
- ✅ Relational databases with constraint integrity
- ✅ Dynamic search and export endpoints
- ✅ Interactive frontend dashboards (async JS)
- ✅ Job listing aggregators
- ✅ E-commerce monitoring platforms
- ✅ News and content aggregation services

### Production Cloud Services (Heroku + PostgreSQL)
- ✅ Live cloud-deployed web applications (Heroku)
- ✅ PostgreSQL-backed APIs with persistent storage
- ✅ Health check endpoints for uptime monitoring
- ✅ Automated scheduled scrapers (Heroku Scheduler)
- ✅ Environment-variable-driven config (no secrets in source code)
- ✅ Production-grade deployments with gunicorn

---

## 📈 Progress Comparison

| Feature | Week 1 (BeautifulSoup) | Week 2 (Selenium) | Week 3 (Flask + SQLite) |
|---------|----------------------|-------------------|------------------------|
| **Rendering** | Static HTML only | Full JS execution ✅ | N/A — server-side ✅ |
| **Forms** | Can't submit | Full automation ✅ | API endpoints ✅ |
| **Storage** | CSV / JSON | CSV / JSON | Relational DB ✅ |
| **Speed** | Very fast | Optimized headless ✅ | Indexed queries ✅ |
| **Deployment** | Local scripts | Server-ready ✅ | REST API + UI ✅ |
| **Data Integrity** | None | None | Foreign Keys + Constraints ✅ |

**Conclusion:** Each week unlocked a new layer. Week 1 taught fundamentals, Week 2 unlocked dynamic web, Week 3 made it production-grade. 🚀

---

## 🎓 Learning Approach

This journey followed a **research-first, step-by-step methodology:**

1. **Small Steps:** Break every task into tiny, manageable pieces
2. **Try First:** Attempt solutions before asking for help
3. **Research:** Google errors and concepts independently
4. **Understand Why:** Focus on concepts, not memorization
5. **Build Real Projects:** Apply skills to actual problems
6. **Debug Systematically:** Read error messages, use print statements
7. **Document Everything:** Track progress, decisions, and learnings

**Key Insights:**
- Professional developers don't memorize syntax — they know what to search for
- Big projects are just lots of small steps done one at a time
- UTF-8 encoding matters for production code
- Modular architecture makes code maintainable and testable
- Headless mode is essential for server deployment
- Loose coupling prevents interface breakage as systems grow

---

## 👨‍💻 Author

**Learning Journey:** 20 Days of Intensive Practice

**Goal:** Build freelance-ready web scraping and full-stack automation skills

**Status:**
- ✅ Week 1 COMPLETE — BeautifulSoup mastery
- ✅ Week 2 COMPLETE — Selenium mastery
- ✅ Week 3 COMPLETE — Database + REST API + Full-Stack mastery
- ✅ Week 4 COMPLETE — Cloud Deployment + PostgreSQL + Heroku mastery

**Portfolio Projects:**
1. 📚 Book Price Tracker (BeautifulSoup + email alerts)
2. 🛒 Dynamic E-Commerce Price Monitor (Selenium + CSV history)
3. 💼 JobHarvest Full-Stack Aggregator (Flask + SQLite3 + async UI)
4. ☁️ JobHarvest Cloud Deployment (PostgreSQL + Heroku + Scheduler)

---

## 📄 License & Ethics

This project is for **educational purposes only.**

**Ethical Scraping Guidelines Followed:**
- ✅ Only scraped practice / sandbox websites
- ✅ Used polite delays between requests (`time.sleep`)
- ✅ Respected `robots.txt`
- ✅ No excessive server load
- ✅ Proper `User-Agent` headers
- ✅ No personal data collection
- ✅ API keys stored in `.env` files, excluded from source control

**Always remember:**
- Check website Terms of Service
- Respect rate limits
- Don't scrape personal data
- Be a good internet citizen

---

## 🙏 Acknowledgments

- **books.toscrape.com** — Practice scraping sandbox
- **the-internet.herokuapp.com** — Selenium practice site
- **python.org** — Live job listing data
- **OpenWeatherMap API** — Weather data source
- **ZenQuotes API** — Quote data source
- **Stack Overflow** — Countless debugging solutions
- **Python Documentation** — Official language reference
- **Selenium Documentation** — Browser automation guide
- **Flask Documentation** — Web framework reference

---

## 📫 Connect

Want to follow my learning journey or collaborate?

**GitHub:** https://github.com/marxhandler-dot  
**E-mail:** marxhandler@gmail.com

---

**Built with 🔥, Python, Selenium, Flask, SQLite3, PostgreSQL, and lots of coffee ☕**

**Week 1 Status: CONQUERED ✅**  
**Week 2 Status: DOMINATED ✅**  
**Week 3 Status: SHIPPED ✅**  
**Week 4 Status: DEPLOYED ✅**

---

*"The best way to learn is to build. The best way to build is to start small and iterate."*

*This repository represents 20 days of intensive learning, 1,200+ records scraped, 35+ projects built, 4 portfolio applications delivered, countless bugs squashed, and a complete journey from static HTML scraping to live cloud-deployed production services. From `requests.get()` to REST APIs. From BeautifulSoup to Flask. From SQLite3 to PostgreSQL on Heroku. From beginner to builder.* 🚀

---

## 🎯 What's Next?

**Potential Week 5 Topics:**
- Advanced Selenium (frames, JavaScript execution injection)
- CAPTCHA handling strategies
- Proxy rotation and IP management
- Distributed scraping with Scrapy
- Cloud deployment on AWS / Railway (expanding beyond Heroku)
- Real-time data pipelines
- Authentication and rate-limited API handling
- Docker containerization for scraping services

**Stay tuned!** 🚀