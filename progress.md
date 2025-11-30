# My Web Scraping Journey

## Day 1 - 11/16/25 ✅ COMPLETED
**Time spent:** ~2-3 hours
**Mood:** 🔥 Feeling great!

### What I learned:
- Made my first API requests with Python
- Handled JSON responses
- Fixed a bug with None values (bio field)
- Built error handling that prevents crashes
- Learned about status codes (200, 404)
- Used try-except blocks

### Challenges faced:
- TypeError with None bio field - SOLVED by using `or` operator
- Typo in RequestException - FIXED by reading error message

### Mini wins:
- Pulled live data from GitHub API
- Added company and location fields on my own
- Script handles 3 different error scenarios

### Tomorrow's goal:
- Day 2: Weather API and custom headers
- Build a quote fetcher

### Notes:
This is awesome! I can already see how this becomes freelance work. 
Vibe coding is real! 💪

## Day 2 - 11/17/25 ✅ COMPLETED
**Time spent:** ~3-4 hours
**Mood:** 🔥🔥 On fire!

### What I learned:
- Worked with multiple APIs (weather, quotes)
- Mastered HTTP headers and User-Agent
- Debugged header hyphen vs underscore issue
- Built 5 different working scripts
- Saved data to files with timestamps

### Projects built:
1. Interactive weather checker
2. Multi-city weather reporter  
3. Weather report generator (with file save)
4. HTTP header tester
5. Daily quote fetcher and saver

### Challenges faced:
- File path confusion - SOLVED with absolute paths
- User_Agent typo - SOLVED (hyphen not underscore!)
- Understanding why headers matter

### Mini wins:
- All 6 cities weather fetched successfully
- Built a tool I'll actually use daily (quotes!)
- Seeing the difference between bot vs browser headers
- 5/5 quotes saved perfectly

### Tomorrow's goal:
- Day 3: BeautifulSoup and HTML parsing
- First real website scraping!

### Notes:
This is getting addictive! I can see how everything connects.
Headers = making bots look human = getting past blocks.
Can't wait to scrape actual websites tomorrow! 💪

## Day 3 - 11/20/25 ✅ COMPLETED
**Time spent:** ~3-4 hours
**Mood:** 🔥🔥🔥 CRUSHING IT!

### What I learned:
- Installed and mastered BeautifulSoup
- Parsed HTML like a detective 🔍
- Used find() and find_all() methods
- Extracted data from real websites
- Handled corporate network restrictions
- Inspected HTML with browser DevTools
- Worked with HTML attributes (['title'], ['class'])
- Converted text ratings to visual stars ⭐

### Projects built:
1. HTML structure learning script
2. Element finding practice script
3. Book scraper (books.toscrape.com)
   - Extracted titles, prices, and ratings
   - Added star emoji display
   - Scraped 20 books successfully

### Challenges faced:
- SSL certificate error on corporate network - SOLVED by switching HTTP
- 403 Forbidden error - SOLVED by adding headers
- quotes.toscrape.com blocked - SOLVED by finding alternative sites
- Understanding HTML structure - SOLVED by inspecting elements
- Navigating nested tags (h3 -> a -> title attribute)

### Mini wins:
- Tested 5 websites, found 4 that work! ✅
- Successfully scraped from corporate network
- Made beautiful star rating display (⭐⭐⭐⭐⭐)
- Extracted multiple data types from one page
- Understood class attributes are lists
- Problem-solved network issues independently

### Favorite moment:
Seeing those star emojis appear for the first time! 
And realizing I can scrape real websites now! 🎉

### Tomorrow's goal:
- Day 4: CSS Selectors and multi-page scraping
- Learn more advanced BeautifulSoup techniques
- Maybe try scraping multiple pages?

### Notes:
THIS is where it all clicked! I'm not just making API calls anymore - 
I'm extracting data from REAL websites! The inspect element tool is 
my new best friend. Every website is now just HTML I can parse.
Corporate network tried to stop me but I found a way around it.
Real problem-solving today! 💪🔥

Books scraped: 20 | Data points extracted: 60 | Stars earned: ⭐⭐⭐⭐⭐

## Day 4 - 11/23/25 ✅ COMPLETED
**Time spent:** ~4-5 hours
**Mood:** 🔥🔥🔥🔥 ABSOLUTELY CRUSHING IT!

### What I learned:
- Mastered CSS Selectors (.select() and .select_one())
- Understood parent-child selectors (article.product_pod)
- Navigated HTML trees (parents, children, siblings)
- Built automatic multi-page pagination scraper
- Debugged URL construction issues
- Used time.sleep() for polite scraping
- Handled different URL formats across pages

### Projects built:
1. CSS selectors practice script
   - Compared .find() vs .select() methods
   - Extracted 20 books with selectors
2. HTML tree navigation script
   - Found parents, children, siblings
   - Looped through multiple elements
3. **MEGA PROJECT: Multi-page book scraper** 🚀
   - Automatically scraped 50 pages
   - Collected 1,000 books total
   - Handled pagination links dynamically
   - Added polite delays between requests

### Challenges faced:
- CSS selector syntax confusion - SOLVED by experimenting
- Next sibling didn't work on first try - SOLVED with find_all()
- **BIG BUG:** URL construction failing after page 1
  - Issue: 'catalogue/page-2.html' vs 'page-3.html' formats
  - Root cause: Variable name typo (nextpage vs next_page)
  - SOLVED by fixing variable assignment and debugging output
- Running Python inside Python terminal - SOLVED (exit first!)

### Mini wins:
- Discovered article.product_pod gets ALL 20 books ✅
- Found star-rating has TWO classes ['star-rating', 'Three']
- Successfully debugged with print statements
- Fixed my own typo bug without giving up! 💪
- Watched my scraper automatically go through 50 pages
- Patient problem-solving paid off!

### Code quality improvements:
- Added debug print statements
- Used proper variable naming (next_page not nextpage)
- Structured code with functions (scrape_page)
- Added helpful comments

### Favorite moment:
Watching the terminal print "Scraping page 1... 2... 3..." all the way 
to 50 pages and seeing "✅ Scraped 1,000 total books"! 
That's when I realized I built something POWERFUL! 🎉

### Stats:
- Books scraped: **1,000** 📚
- Pages scraped: **50**
- Time saved vs manual: ~10 hours
- Bugs fixed: 3
- Debugging skills: LEVELED UP 🆙

### Tomorrow's goal:
- Day 5: Save all this data to CSV and JSON
- Learn data analysis and processing
- Make the data actually usable!

### Notes:
TODAY WAS HUGE! I went from scraping 20 books to 1,000 books 
automatically. Multi-page scraping felt impossible at first, but 
breaking it down step-by-step made it click. The bug with 
'nextpage' vs 'next_page' taught me to READ MY CODE CAREFULLY.

Learning to debug is just as important as learning to code. 
Adding those print statements saved me! Now I have a scraper that 
could work on ANY paginated site with small modifications.

I'm not just following tutorials anymore - I'm BUILDING REAL TOOLS! 🔥💪

This is the turning point. I can see the freelance possibilities now.

## Day 5 - 11/26/25 ✅ COMPLETED
**Time spent:** ~3-4 hours
**Mood:** 🔥🔥🔥🔥🔥 DATA MASTERY UNLOCKED!

### What I learned:
- Saved scraped data to CSV format (Excel-compatible)
- Mastered JSON file operations (dump and load)
- Cleaned data with regex (removed currency symbols)
- Performed statistical analysis on scraped data
- Converted strings to floats for calculations
- Used csv.DictWriter for structured data export
- Understood the difference between CSV and JSON use cases
- Implemented data verification (save → load → verify cycle)

### Projects built:
1. **CSV Data Saver** (save_to_csv.py)
   - Scraped 20 books to CSV
   - Created Excel-ready spreadsheet
   - Used proper encoding (UTF-8)
2. **JSON Data Handler** (save_to_json.py)
   - Saved data to JSON with clean formatting
   - Loaded data back and verified integrity
   - Added comprehensive error checking
3. **Data Analysis Tool** (analyze_books.py)
   - Calculated average book price (£38.05)
   - Found most expensive book (£57.25)
   - Found cheapest book (£13.99)
   - Processed 20 books with full statistics

### Challenges faced:
- Missing CSV file initially - SOLVED by checking working directory
- Missing parentheses on .strip() - SOLVED by reading error message carefully
- Understanding CSV vs JSON formats - SOLVED through research
- Cleaning price strings (£ symbols) - SOLVED with regex pattern matching
- TypeError with builtin_function_or_method - SOLVED by adding () to strip

### Mini wins:
- **CHANGED MY LEARNING STRATEGY!** 🎯
  - Decided to research and Google instead of getting full code
  - This develops research skills AND understanding simultaneously
  - Learning HOW to learn, not just WHAT to learn
- CSV opened perfectly in Excel ✅
- JSON round-trip successful (save + load + verify)
- Professional-level code commenting throughout
- Used regex confidently for first time
- Data is now actually USABLE for reports/clients

### Code quality improvements:
- Extremely detailed comments explaining WHY, not just WHAT
- Clean section organization with headers
- Used f-strings for dynamic messages
- Added error checking (if list is empty)
- Used variables for filenames (easy to change)
- Formatted floats to 2 decimal places for readability

### Research skills developed:
- Successfully Googled "Python write CSV file"
- Found csv.DictWriter documentation
- Researched json.dump() and json.load() independently
- Learned regex pattern matching for data cleaning
- Used max/min functions with key parameters

### Favorite moment:
Opening books.csv in Excel and seeing clean, organized data!
And realizing I can now deliver actual USABLE results to clients.
Also - changing my learning approach to research-first was a game changer! 💡

### Stats:
- Files created: **3** (CSV + 2 JSON files)
- Data formats mastered: **2** (CSV, JSON)
- Books analyzed: **20**
- Price range discovered: **£13.99 - £57.25**
- Lines of professional comments written: **~50**
- Learning strategy: **UPGRADED** 🆙

### Tomorrow's goal:
- Day 6-7: MINI PROJECT - Price Tracker!
- Combine all skills: scraping + saving + analysis
- Build a complete portfolio-worthy project
- This becomes my first real "product"!

### Notes:
HUGE MINDSET SHIFT TODAY! I realized I don't need to be given code - 
I can RESEARCH and BUILD it myself. This is how real developers work.
The moment I said "just tell me what to search for" was when I took 
control of my own learning. 🔥

Now I understand the full pipeline: Scrape → Clean → Save → Analyze.
This is what clients pay for! Not just raw data, but INSIGHTS.

My code comments are getting professional-level. I'm not just learning
syntax anymore - I'm learning to write code that OTHER PEOPLE can 
understand and maintain. That's the real skill.

CSV for simple data, JSON for complex structures. Excel for clients,
JSON for APIs. Everything is starting to make sense now.

Ready to build something REAL tomorrow! 💪📊

---

## Day 6-7 - 11/29-11/30/25 ✅ COMPLETED - MINI PROJECT!
**Time spent:** ~6-8 hours over 2 days
**Mood:** 🔥🔥🔥🔥🔥🔥 I BUILT A REAL PRODUCT!

### 🎯 THE MINI PROJECT: Book Price Tracker
A complete end-to-end web scraping and analysis system that automatically finds deals!

### What I learned:
- Combined ALL skills from Days 1-5 into one cohesive project
- Built modular, reusable functions across multiple files
- Imported functions between Python files (code reuse!)
- Created automated report generation system
- Used os.makedirs() to create directories programmatically
- Handled missing columns gracefully (author field bug)
- Broke down complex projects into manageable steps
- Professional project documentation with README.md

### Projects built:
1. **price_tracker.py** - The core scraper
   - Multi-page scraping (3 pages, 60 books)
   - Extracted: title, price, star rating, availability, timestamp
   - Converted star ratings from text to numbers (1-5)
   - Created helper function get_price_number()
   - Saved to CSV with proper data types
   - Added testing limit (3 pages for speed)

2. **analyze_prices.py** - The data analyst
   - Loaded and processed CSV data
   - Converted string prices/ratings to float/int
   - Calculated statistics (avg: $35.00)
   - Found most expensive ($57.31) and cheapest ($12.84)
   - **DEAL FINDER**: Found 13 books under $35 with 4+ stars
   - Sorted deals by price (lowest first)
   - Professional error handling throughout

3. **deal_alerts.py** - The report generator
   - Imported functions from analyze_prices.py (code reuse!)
   - Generated formatted text reports
   - Created reports/ directory automatically
   - Used datetime for unique filenames (YYYY-MM-DD format)
   - Found 6 books under $20 with 4+ stars
   - Sorted and ranked deals in report
   - Professional report formatting

4. **README.md** - Professional documentation
   - Project description and features
   - Installation instructions
   - Usage examples with code
   - File structure explanation
   - Future improvement ideas
   - Learning journey summary

### Challenges faced:
- **Author column missing** - tried to print author that doesn't exist
  - SOLVED by removing author from output (KeyError taught me to check data!)
- **Reports directory doesn't exist** - FileNotFoundError
  - SOLVED with os.makedirs() to auto-create folder
- **Breaking down large project** - felt overwhelming at first
  - SOLVED by tackling ONE small step at a time
- **Import confusion** - didn't understand code reuse initially
  - SOLVED by learning imports don't copy code, they reference it

### Mini wins:
- **STEP-BY-STEP APPROACH WORKS!** 🎯
  - Asked Claude to break things into small steps
  - Completed each step before moving to next
  - Never felt overwhelmed when taking it slow
- Built 3 interconnected Python files that work together ✅
- CSV file with 60 books, clean data types ✅
- Deal analysis working perfectly (13 deals found!) ✅
- Automated report generation with dated filenames ✅
- Professional README like real GitHub projects ✅
- Code is modular and reusable ✅

### Code quality achievements:
- Functions with clear docstrings
- Comprehensive error handling (try/except everywhere)
- Type validation (isinstance checks)
- Clean variable names
- Organized imports
- Professional comments explaining WHY
- Sorted output for better readability
- Used operator.itemgetter() for clean sorting

### Favorite moments:
1. Seeing the first CSV open in Excel with perfect data! 📊
2. Finding 13 deals under $35 - "THIS WORKS!" 🎉
3. Opening the generated report file - felt like a real product! 📝
4. Realizing I can import my own functions - code reuse unlocked! 🔓
5. README looking like a professional GitHub project! 💼

### Stats - THE BIG PICTURE:
- **Total files created: 4** (3 Python + 1 README)
- **Total lines of code: ~300+**
- **Books tracked: 60**
- **Pages scraped: 3**
- **Deals found: 13** (under $35) / **6** (under $20)
- **Best deal: $14.27** for 4-star book!
- **Time to run full pipeline: ~5 seconds**
- **Manual time saved: Hours of browsing!**

### Real-world applications I can see:
- Track prices on e-commerce sites
- Monitor product availability
- Find sales and deals automatically
- Generate daily reports for clients
- Alert when specific items go on sale
- Compare prices across websites
- Build a deal-finding service

### Tomorrow's goal:
**WEEK 1 COMPLETE!** 🎊
Time to celebrate, then move to Week 2:
- Selenium for dynamic websites
- Handling JavaScript-heavy sites
- Browser automation

### Notes:
THIS WAS IT. THE MOMENT EVERYTHING CLICKED. 🔥🔥🔥

I didn't just learn web scraping - I built a COMPLETE PRODUCT from scratch.
Something I could actually show to an employer or client RIGHT NOW.

The mini project taught me that big projects are just lots of small steps
done one at a time. When Claude broke it down ("done?" "done." "next step"),
I never felt stuck or overwhelmed. That's the key to learning: small wins
that build into something big.

I can now:
✅ Scrape any website with pagination
✅ Save data in multiple formats
✅ Analyze data and find insights
✅ Generate automated reports
✅ Document projects professionally
✅ Build modular, reusable code
✅ Debug my own errors
✅ Research solutions independently

The "research-first" approach from Day 5 + "step-by-step" from Day 6-7 =
UNSTOPPABLE LEARNING COMBO! 💪

I started Week 1 never having scraped a website. I'm ending it with a
portfolio project that demonstrates real automation skills. 

This isn't tutorial hell anymore. This is BUILDING. This is REAL.

**Week 1: CONQUERED.** 🏆

Books scraped this week: 1,080 | Functions written: 15+ | Bugs squashed: 10+
Portfolio projects: 1 COMPLETE | Confidence level: THROUGH THE ROOF! 🚀