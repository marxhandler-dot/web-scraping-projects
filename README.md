# 🚀 Web Scraping Learning Journey - Week 1

A comprehensive 7-day web scraping bootcamp covering HTTP requests, HTML parsing, multi-page scraping, data analysis, and automation. This repository contains all projects and scripts built during my intensive Week 1 learning journey.

## 📚 Learning Path Overview

### Week 1: Web Automation & Scraping Foundation
- **Day 1:** HTTP Requests & API Integration
- **Day 2:** Working with APIs & Custom Headers
- **Day 3:** HTML Parsing with BeautifulSoup
- **Day 4:** CSS Selectors & Multi-Page Scraping
- **Day 5:** Data Storage & Analysis (CSV/JSON)
- **Day 6-7:** MINI PROJECT - Book Price Tracker

---

## 📁 Project Structure
```
web-scraping-projects/
├── day1-requests/
│   ├── first_request.py
│   ├── understanding_responses.py
│   └── handle_errors.py
│
├── day2-apis/
│   ├── weather_api.py
│   ├── headers_demo.py
│   ├── quote_api.py
│   └── daily_quotes.txt
│
├── day3-beautifulsoup/
│   ├── learn_html.py
│   ├── finding_elements.py
│   └── first_real_scrape.py
│
├── day4-advanced/
│   ├── css_selectors.py
│   ├── navigate_tree.py
│   └── multi_page_scraper.py
│
├── day5-saving-data/
│   ├── save_to_csv.py
│   ├── save_to_json.py
│   ├── analyze_books.py
│   ├── books.csv
│   └── books.json
│
└── day6-7-project/ (MINI PROJECT)
    ├── price_tracker.py
    ├── analyze_prices.py
    ├── deal_alerts.py
    ├── books_prices.csv
    ├── reports/
    │   └── deal_report_YYYY-MM-DD.txt
    └── README.md
```

---

## 🎯 Featured Project: Book Price Tracker (Days 6-7)

### What It Does
A complete automated system that scrapes book data, analyzes pricing trends, and generates deal alerts.

**Key Features:**
- Multi-page web scraping (auto-pagination)
- Price & rating analysis
- Deal detection algorithm
- Automated daily reports
- CSV data export

### Quick Start
```bash
# Navigate to mini project
cd day6-7-project

# Install dependencies
pip install requests beautifulsoup4 lxml

# Run the complete pipeline
python price_tracker.py      # Scrape data
python analyze_prices.py      # Analyze deals
python deal_alerts.py         # Generate report
```

**Output Example:**
```
✅ Scraped 60 total books from 3 pages!
Average price: $35.00
Total deals found: 13 (under $35, 4+ stars)
Report saved to: reports/deal_report_2025-11-30.txt
```

---

## 📖 Day-by-Day Breakdown

### Day 1: First API Requests
**Skills Learned:** HTTP requests, JSON handling, error handling

**Projects:**
- `first_request.py` - Basic GET requests to GitHub API
- `understanding_responses.py` - Parsing JSON responses
- `handle_errors.py` - Try/except blocks and error handling

**Key Concepts:** Status codes (200, 404), JSON parsing, exception handling

---

### Day 2: APIs & Headers
**Skills Learned:** Custom headers, multiple APIs, file I/O

**Projects:**
- `weather_api.py` - Fetch weather data for multiple cities
- `headers_demo.py` - Understanding User-Agent headers
- `quote_api.py` - Daily quote fetcher with timestamps

**Key Concepts:** HTTP headers, API rate limiting, data persistence

---

### Day 3: BeautifulSoup Basics
**Skills Learned:** HTML parsing, element selection, web scraping fundamentals

**Projects:**
- `learn_html.py` - Parse HTML structure
- `finding_elements.py` - Using find() and find_all()
- `first_real_scrape.py` - Scrape books from real website

**Key Concepts:** DOM navigation, CSS classes, HTML attributes

**Achievement:** Successfully scraped 20 books with titles, prices, and ratings! 🎉

---

### Day 4: Advanced Scraping
**Skills Learned:** CSS selectors, pagination, multi-page scraping

**Projects:**
- `css_selectors.py` - Master .select() syntax
- `navigate_tree.py` - HTML tree navigation (parent/child/sibling)
- `multi_page_scraper.py` - **Automatically scraped 1,000 books from 50 pages!**

**Key Concepts:** CSS selector syntax, pagination logic, polite scraping (time.sleep)

**Breakthrough Moment:** Built scraper that automatically follows "Next" page links! 🚀

---

### Day 5: Data Management
**Skills Learned:** CSV/JSON operations, data cleaning, statistical analysis

**Projects:**
- `save_to_csv.py` - Export data to Excel-compatible format
- `save_to_json.py` - JSON serialization and deserialization
- `analyze_books.py` - Calculate statistics (avg, min, max, deals)

**Key Concepts:** File I/O, data type conversion, regex for cleaning, statistical analysis

**Key Insight:** Learned to research solutions independently instead of copy-pasting code!

---

### Day 6-7: MINI PROJECT - Complete System
**Skills Learned:** Project architecture, modular code, automation, documentation

**The Complete Pipeline:**

1. **price_tracker.py** - Data Collection
   - Scrapes multiple pages automatically
   - Extracts: title, price, rating, availability, timestamp
   - Converts data types (text ratings → numbers)
   - Saves to CSV

2. **analyze_prices.py** - Data Analysis
   - Loads and validates CSV data
   - Calculates price statistics
   - Identifies deals (below avg price + high ratings)
   - Sorts and ranks results

3. **deal_alerts.py** - Report Generation
   - Generates formatted text reports
   - Auto-creates reports directory
   - Uses dated filenames
   - Professional formatting

**Final Results:**
- ✅ 60 books scraped and analyzed
- ✅ 13 deals found (under $35, 4+ stars)
- ✅ 6 premium deals (under $20, 4+ stars)
- ✅ Automated report generation working
- ✅ Professional documentation complete

---

## 🛠️ Technologies & Libraries

- **Python 3.x** - Core programming language
- **Requests** - HTTP library for making web requests
- **BeautifulSoup4** - HTML/XML parsing and navigation
- **lxml** - Fast XML/HTML parser
- **CSV module** - Data export and import
- **JSON module** - Data serialization
- **Datetime** - Timestamps and date formatting
- **Re (regex)** - Data cleaning and pattern matching

---

## 💡 Key Skills Developed

### Technical Skills
- ✅ Web scraping with requests + BeautifulSoup
- ✅ Multi-page pagination handling
- ✅ Data extraction and cleaning
- ✅ CSV/JSON file operations
- ✅ Statistical data analysis
- ✅ Error handling and validation
- ✅ Modular code architecture
- ✅ Function imports and code reuse

### Problem-Solving Skills
- ✅ Debugging with print statements
- ✅ Reading error messages carefully
- ✅ Independent research (Googling solutions)
- ✅ Breaking complex problems into small steps
- ✅ Testing incrementally
- ✅ Adapting to network restrictions

### Professional Skills
- ✅ Clean code with comments
- ✅ Professional documentation
- ✅ Git version control
- ✅ Project organization
- ✅ README writing
- ✅ Portfolio development

---

## 📊 Week 1 Statistics

- **Total Projects:** 15+ scripts across 7 days
- **Total Code Lines:** 800+ lines written
- **Books Scraped:** 1,080+ (20 + 1000 + 60)
- **Pages Scraped:** 50+ pages automated
- **Functions Created:** 20+
- **Bugs Fixed:** 15+
- **Research Sessions:** Countless Google searches!
- **"Aha!" Moments:** Too many to count! 💡

---

## 🚀 What's Next: Week 2 Preview

- **Selenium** - Browser automation for JavaScript-heavy sites
- **Dynamic content** - Handling AJAX and lazy-loading
- **Form submissions** - Login and interaction automation
- **Headless browsing** - Running browsers in background
- **Advanced techniques** - CAPTCHA handling, proxies, etc.

---

## 🎓 Learning Approach

This journey followed a **research-first, step-by-step methodology:**

1. **Small Steps:** Break every task into tiny, manageable pieces
2. **Try First:** Attempt solutions before asking for help
3. **Research:** Google errors and concepts independently
4. **Understand Why:** Focus on concepts, not memorization
5. **Build Real Projects:** Apply skills to actual problems
6. **Document Everything:** Track progress and learnings

**Key Insight:** Professional developers don't memorize syntax - they know what to search for and how to debug. This week taught me to think like a developer, not just code like one.

---

## 📝 Daily Progress Logs

Detailed daily reflections, challenges, and wins are documented in `progress.md`

**Highlights:**
- Day 1: "This is awesome! I can see how this becomes freelance work."
- Day 3: "Every website is now just HTML I can parse!"
- Day 4: "I'm not just following tutorials - I'm BUILDING REAL TOOLS!"
- Day 5: "Learning HOW to learn, not just WHAT to learn."
- Day 6-7: "THIS IS IT. THE MOMENT EVERYTHING CLICKED. I BUILT A REAL PRODUCT!"

---

## 👨‍💻 Author

**Learning Journey Started:** November 2025

**Background:** Transitioning into web automation and data extraction

**Goal:** Build freelance-ready web scraping skills in 4 weeks

**Current Status:** Week 1 COMPLETE! 🎉

---

## 📄 License & Ethics

This project is for **educational purposes only**. 

**Ethical Scraping Guidelines Followed:**
- ✅ Only scraped practice/sandbox websites (books.toscrape.com)
- ✅ Used polite delays (time.sleep) between requests
- ✅ Respected robots.txt
- ✅ No excessive server load
- ✅ Proper User-Agent headers

**Always remember:**
- Check website Terms of Service before scraping
- Respect rate limits
- Don't scrape personal data
- Be a good internet citizen

---

## 🙏 Acknowledgments

- **books.toscrape.com** - Practice scraping sandbox
- **Stack Overflow** - Countless debugging solutions
- **Python Documentation** - Official references
- **Claude AI** - Learning guide and debugging assistant

---

## 📫 Connect

Want to follow my learning journey or collaborate?

*[GitHub: https://github.com/marxhandler-dot, E-mail: marxhandler@gmail.com]*

---

**Built with 🔥, Python, and lots of coffee ☕**

**Week 1 Status: CONQUERED ✅**

---

*"The best way to learn is to build. The best way to build is to start small and iterate."*

*This repository represents 7 days of intensive learning, 1000+ books scraped, countless bugs fixed, and the beginning of a new skill set. Week 1 complete. Week 2, here I come! 🚀*