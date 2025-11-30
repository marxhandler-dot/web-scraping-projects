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