# Week 1 Progress Log

## Day 1 - 2/20/26
- ✅ Installed Python and VS Code
- ✅ Made first API request
- ✅ Handled errors properly

- 💭 Notes: 
# Mental Models & Development Autonomy

## 🧠 Key Strengths
* **Concept Synthesis:** Successfully linking new logic architectures back to historical codebases (e.g., the weather application) to construct a cohesive mental model.
* **Experimental Mindset:** Maintaining a high level of technical curiosity by actively running parallel tests on different methods, such as validating data payloads with and without `.json()`.
* **Deep Understanding:** Thoroughly grasping the structural "why" behind software engineering best practices, specifically why targeted error handling is vastly superior to generic try/except rules.

## 🛠️ Development Focus & Action Items
* **Self-Correction vs. Seeking Validation:** Actively curbing the habit of seeking immediate confirmation (e.g., asking "is this right?") before executing code.
  * *Action Item:* Trust your engineering instincts and hit run. Prioritize the practice of "failing fast" over seeking permission to proceed.


## Day 2 - 2/21/26
- ✅ Worked with weather API
- ✅ Learned about headers
- ✅ Saved data to files
- ✅ Built a quote fetcher

- 💭 Notes: 
# Developer Independence & Architectural Planning

## 🧠 Core Strengths & Key Wins
* **Independent Debugging:** Demonstrating an excellent ability to self-correct by successfully isolating bracket syntax errors, list logic defects, and file-saving omissions entirely on my own.
* **Proactive Edge Case Thinking:** Looking critically beyond basic "happy path" requirements to evaluate potential data conflicts (e.g., catching a city named "Done").
* **Knowledge Synthesis:** Automatically migrating architectural setups from previous sessions (like `python-dotenv` environments) into fresh projects without being asked.
* **Action-First Mentality:** Successfully broke the "permission seeking" loop; shifting entirely away from asking "is this right?" to actively writing the code first and analyzing it after.

## 🛠️ Areas for Growth & Action Items
* **First-Principles Thinking:** Guard against "autopiloting" directly into familiar toolsets (e.g., JSON handling) for every technical challenge.
  * *Action Item:* Pause prior to implementation to identify the leanest possible engineering path instead of defaulting to comfort zones.
* **Proactive Error Planning:** Transition systematically from reactive debugging to predictive error handling.
  * *Action Item:* Channel a senior mindset by explicitly mapping out: *What could realistically crash right here?* before structuring the happy path.
* **Documentation-First Research:** Break the habit of relying on a mentor for tool-specific lookups (e.g., file open modes).
  * *Action Item:* Prioritize official Python Docs or technical resources to find answers independently before escalating questions.


## Day 3 - 2/27/26
- ✅ Installed BeautifulSoup4 and lxml
- ✅ Parsed HTML structure using .prettify()
- ✅ Extracted elements by tag, class, and ID
- ✅ Scraped live quote data from the web

- 💭 Notes: 
# Internal Wins & System Resilience

## 🧠 Internal Wins (Strengths)
* **Debug Game:** Remaining calm and analytical when core exceptions (`SSL`, `KeyError`, `ImportError`) trigger, relying on full traceback analysis rather than guessing.
* **Pattern Recognition:** Smoothly cross-pollinating application logic across separate tasks (e.g., deploying `enumerate()` and `["key"]` dictionary accessors independently).
* **Resourcefulness:** Exhibiting professional engineering behavior by independently researching complex syntax structures prior to asking for mentor assistance.

## 🔍 Focus Areas (Growth)
* **Syntax Precision:** Eliminating trivial but costly typing mistakes (e.g., mixing up hyphens vs. underscores, or dropping file extensions).
* **Pre-Flight Check:** Slowing down to cross-verify written locator selectors against the live Browser Inspector viewport before executing scripts.
* **Self-Trust:** Committing to an initial code structure attempt before looking for the "perfect" solution; personal engineering instincts are proven to be highly reliable.

## 🌐 The Big Picture
* **Resilience > Perfection:** Developing the professional capacity to absorb and resolve "off-roadmap" system chaos like blocked endpoints or expired security certificates.


## Day 4 - 3/2/26
- ✅ Mastered CSS selectors using .select() and .select_one()
- ✅ Navigated the HTML tree using parent, child, and sibling methods
- ✅ Built a multi-page scraper that automatically follows "Next" buttons
- ✅ Implemented responsible scraping with time.sleep() delays

- 💭 Notes: 
# Key Wins & Debugging Workflow

## ✅ Key Wins & Strengths
* **Debugging Workflow:** Confirmed a structured troubleshooting methodology by carefully reading tracebacks and testing hypotheses instead of guessing.
* **Conceptual Models:** Successfully designed an "RPG Dungeon" analogy for URL traversal, proving the high value of personal mental models to simplify complex logic.
* **Documentation:** Maintained high script-commenting standards that produce exceptionally clear, helpful, and easily readable code records.

## 🛠️ Areas for Improvement (The "Pre-Flight" List)
* **Think Before Typing:** Resist the urge to write code immediately; explicitly separate dynamic variables from static values first to completely eliminate hardcoding.
* **Dry Running:** Manually trace execution logic using a simple test case before hitting the "Run" button to trap edge cases early.
* **Strategic Question:** Prior to launching any loop pattern, constantly ask yourself: *What exactly changes between these iterations?*

## 💡 Mindset Check
* **The Learning Process:** Confusion is never a failure; it is the exact boundary where skill-building happens. The independent struggle to find a solution is the ultimate goal, not an inconvenient side effect.


## Day 5 - 3/5/26
- ✅ Scraped book Title, Price, and Availability from the catalog page
- ✅ Saved scraped book data to books.csv using csv.DictWriter
- ✅ Added a scraped_date timestamp to each record
- ✅ Exported the same dataset to books.json using the json module
- ✅ Verified JSON output by reopening the file and counting total books
- ✅ Loaded local JSON data without re-scraping the website
- ✅ Cleaned price strings and calculated the Average Book Price
- ✅ Counted "In stock" vs other availability statuses
- ✅ Implemented a price search feature (e.g., books under £20)

- 💭 Notes: 
# Wins & Strategic Process Planning

## ✅ Wins & Progress
* **Concept Retention:** Foundational syntax patterns like `.strip()`, `response.encoding`, and `with open()` have successfully transitioned into pure muscle memory.
* **Self-Correction:** Independently caught and resolved an `AttributeError` by identifying a selector mismatch, proving a sharper debugging intuition.
* **Readability:** Upgraded variable naming conventions (e.g., `book_lists`) and overall structural organization to write highly clean, maintainable code.

## ⚠️ Core Focus for Next Session
* **The "Pause & Plan" Rule:** Curb the habit of coding too quickly. Map out the architectural logic fully before writing a single line to completely eliminate scoping errors.
* **Scoping Question:** Before initializing any variable, explicitly ask: *Does this data need to survive beyond a single loop iteration?*
* **Loop Efficiency:** Combat "loop-itis" by consolidating logic into a single, high-efficiency pass instead of scattering tasks across three separate loops.

## 🚀 Growth Mindset
* **The Strategic Goal:** Deliberately shift your development cycle from a "Code then Fix" loop to a "Plan then Code" workflow, saving more engineering time than any keyboard shortcut.


## Day 6 - 3/8/26
- ✅ Set up the price_tracker.py project structure and imported required libraries
- ✅ Created a price cleaning function that converts "£51.77" into a float value
- ✅ Built a multi-page scraping function that loops through catalog pages
- ✅ Extracted book Title, Price, Star Rating, and Availability from each product
- ✅ Converted star-rating words (One–Five) into numeric values
- ✅ Stored each book as a dictionary with title, price, rating, availability, and scraped_date
- ✅ Implemented a delay between requests using time.sleep() to avoid spamming the site
- ✅ Returned all scraped book data as a structured list
- ✅ Saved the scraped data to CSV using a dedicated save function
- ✅ Added a main script section to run the scraper and export results
- ✅ Loaded book data from CSV for offline analysis
- ✅ Converted CSV string values into correct data types (price → float, rating → int)
- ✅ Calculated total books, average price, highest price, and lowest price
- ✅ Identified the best deals (price below average and rating ≥ 4)
- ✅ Sorted and displayed the top 10 best-value books
- ✅ Found and displayed the top 5 most expensive books

- 💭 Notes: 
# Progress & Technical Debt Tracker

## ✅ Progress & "Muscle Memory"
* **Automatic Patterns:** Core data handling tools like `DictWriter`, `datetime`, and list comprehensions are now deeply instinctual and written without looking up syntax.
* **Defensive Coding:** Proactively building application robustness by automatically configuring HTTP headers, file encodings, and robust default fallback states.
* **Logic Wins:** Successfully deployed dictionary defaults using `.get(rating_word, 0)` to gracefully handle missing keys and prevent system crashes.
* **UX Focus:** Designed clean terminal output formatting in `analyze_prices.py` (using column alignment and separators), proving consideration for the end-user experience.

## 🛠️ Technical Debt & Growth Areas
* **Scope Discipline:** Still occasionally initializing variables in the wrong scope blocks inside loops and functions.
  * *Rule of Thumb:* Before declaring a variable, ask: *How long does this data need to live, and which blocks need access to it?*
* **Advanced Syntax:** Dedicate targeted practice to building fluency with Lambda functions and utilizing the `key=` argument inside `sorted()` for cleaner, "Pythonic" data manipulation.

## 💡 Mindset & Strategy
* **Independence:** Transitioning from executing prompts to making confident, standalone architectural choices.
* **The "Struggle":** Embracing the friction felt while wrestling with `analyze_prices.py` as a productive, necessary phase that directly triggered the engineering breakthrough.


## Day 7 - 3/12/26
- ✅ Created deal_alerts.py to detect discounted books from saved CSV data
- ✅ Imported required libraries for CSV reading and timestamp handling
- ✅ Built a deal-checking function that accepts filename and price_threshold parameters
- ✅ Loaded scraped book data from CSV using a dictionary-based reader
- ✅ Converted CSV values to correct data types (price → float, rating → integer)
- ✅ Implemented logic to detect deals based on price threshold and rating ≥ 4
- ✅ Stored qualifying books in a dedicated deals list
- ✅ Generated a timestamped alert file (deal_alerts_YYYYMMDD.txt)
- ✅ Wrote a formatted alert report including title, price, rating, and availability
- ✅ Sorted deals from cheapest to most expensive before writing alerts
- ✅ Printed a success message showing number of deals and alert filename
- ✅ Implemented a no-deals case that informs the user when nothing matches
- ✅ Added a main execution block to run the deal detection script
- ✅ Completed the mini project with scraping, analysis, and automated deal alerts

- 💭 Notes: 
# Dev Log: Session 7 (The Automation Milestone) 🚀

## ✅ Major Wins & Evolution
* **Critical Thinking:** Shifted away from passive learning by identifying and catching multiple mentor errors, demonstrating strong trust in personal logic.
* **Architectural Pattern Recognition:** Successfully mapped environmental configuration (`.env`) architectures from a past weather project over to secure email credentials, actively reusing proven design patterns.
* **Debugging Gut:** Isolated a collection `len()` bug as a data measurement discrepancy rather than a systemic logic error by utilizing targeted `print()` tracing.
* **The Big Picture:** Engineered a complete, multi-layered data pipelines across just 7 sessions: Scraping → File I/O → Data Analysis → Automated Email Integration.

## ⚠️ Technical Friction Points
* **Naming Precision:** Eliminating bugs caused by structural typos (e.g., `"foud"`, `"Prce"`) and avoiding reserved system keyword conflicts (e.g., utilizing `sorted` or `file` as variable names).
* **Self-Review Habit:** Developing a strict "First Pass" workflow. Prior to seeking external input, manually step through code block execution line-by-line to spot immediate on-screen layout errors.

## 💡 Mindset & Growth
* **The Struggle is the Teacher:** Embracing development friction during complex automation builds as the primary mechanism that permanently solidifies technical concepts.
* **Progress Check:** Successfully scaled engineering capabilities from writing basic script entry points to deploying integrated, multi-script software systems inside of a single week.



# Week 2 Progress Log

## Day 8 - 3/14/26
- ✅ Installed Selenium and webdriver-manager inside the virtual environment
- ✅ Configured WebDriver Manager to automatically download the Chrome driver
- ✅ Launched a controllable Chrome browser using Selenium WebDriver
- ✅ Navigated to python.org and retrieved the page title
- ✅ Added delays to observe browser automation in action
- ✅ Closed the browser session cleanly after execution
- ✅ Built a navigation script that visits multiple websites automatically
- ✅ Printed page titles and URLs for each visited website
- ✅ Simulated browser navigation (back, forward, refresh)
- ✅ Located page elements using Selenium locators (ID, Class Name, Tag Name)
- ✅ Retrieved text content and HTML attributes from elements
- ✅ Counted multiple elements using find_elements()
- ✅ Located elements using CSS selectors and link text
- ✅ Extracted upcoming Python events from the python.org event widget
- ✅ Parsed event names and dates from the event list

- 💭 Notes:
# Key Wins & Technical Progress

## ✅ Key Wins & Technical Progress
* **Selenium Mastery:** Successfully engineered a complete automation suite encompassing cross-browser control, multi-site navigation, and five unique element locator strategies.
* **HTML Navigation:** Developed full confidence using the browser inspection tool to pinpoint IDs, classes, and complex nested structures independently.
* **Proactive Architecture:** Actively identifying DRY (Don't Repeat Yourself) structural opportunities and analyzing selector performance tradeoffs (e.g., `CLASS_NAME` vs. `TAG_NAME`).
* **Debugging Growth:** Instantly flagged a `ChromeDriver` version mismatch and systematically isolated a collection `len()` structural bug entirely on my own.

## 🛠️ Areas for Refinement
* **Traceback Discipline:** Slow down and read error logs carefully; critical root causes (such as version `111` vs. `145` environment conflicts) are often explicitly stated in the traceback text.
* **Structural Visualization:** Maintain absolute clarity on loop boundaries and block visibility.
  * *Correction:* Prior to adding lines inside loops, mentally ask: *Am I referencing the global viewport space, or isolated elements bound to the current iteration container?*

## 💡 Growth Summary
* **Speed to Solution:** Architectural turnaround time is incredibly fast, spinning up a fully functional Selenium platform in a single development session.
* **Developer Maturity:** Rapidly shedding the "tutorial follower" mindset and confidently analyzing live DOM trees like a seasoned engineer.


## Day 9 - 3/18/26
- ✅ Set up Selenium scripts for interacting with web elements
- ✅ Located and clicked buttons using CSS selectors
- ✅ Automated repeated clicks to dynamically generate elements
- ✅ Identified and interacted with dynamically created elements (Delete buttons)
- ✅ Verified element removal by checking remaining elements count
- ✅ Typed text into input fields using send_keys()
- ✅ Simulated keyboard actions (Enter key) to submit searches
- ✅ Handled optional elements like cookie popups safely
- ✅ Navigated search results and retrieved page titles
- ✅ Located form input fields using IDs and filled login credentials
- ✅ Submitted forms and captured response messages from the page
- ✅ Extracted and printed feedback after form submission
- ✅ Performed automated search on DuckDuckGo
- ✅ Extracted multiple search results using element locators
- ✅ Parsed and displayed the top 5 search result titles

- 💭 Notes:
# Major Wins & Process Refinement

## ✅ Major Wins & "Mental Library"
* **Pattern Recognition:** Core automation mechanics like `Keys.ENTER`, `driver.title`, and `find_elements` are now second nature and applied without prompting.
* **DOM Confidence:** Navigated deeply nested HTML architectures (e.g., DuckDuckGo) and smoothly extracted structural attributes, showing a major leap in inspection skills.
* **The Self-Review Habit:** Caught and corrected the critical difference between `find_element` (singular) and `find_elements` (plural) prior to execution, preventing major bugs.
* **Efficiency:** Maximized output by completing four fully functional scripts alongside a comprehensive challenge within a single session.

## ⚠️ Technical & Process Refinements
* **CSS Selector Fluency:** Drill the "Big Three" locator strategies until they are completely automatic:
  * `.classname` (The Dot)
  * `#id` (The Hashtag)
  * `[attribute=value]` (The Brackets)
* **Roadmap Discipline:** Avoid logical improvisation (e.g., hunting for a submit button element when the technical blueprint specifically called for sending `Keys.ENTER`).
  * *New Rule:* Read the step, then code the step. Ensure the local implementation mirrors the planned architecture exactly.

## 💡 Mindset & Strategy
* **Stronger Instincts:** Debugging execution speeds are noticeably faster and sharper than they were a mere 24 hours prior.
* **Independence:** Successfully synthesized and chained every technical concept from the entire session to construct a final, working challenge project.


## Day 10 - 3/21/26
- ✅ Understood why elements fail to load due to dynamic content and timing issues
- ✅ Implemented implicit waits to handle general element loading delays
- ✅ Used explicit waits to wait for specific conditions before interacting with elements
- ✅ Demonstrated time.sleep() and understood when (and when not) to use it
- ✅ Built scripts that wait for elements to appear before extracting data
- ✅ Waited for elements to become visible and interactable before actions
- ✅ Detected when elements become clickable and performed interactions safely
- ✅ Handled dynamic content changes using expected conditions
- ✅ Managed loading spinners by waiting for elements to disappear
- ✅ Extracted content only after loading processes completed
- ✅ Implemented scrolling automation using JavaScript execution
- ✅ Handled infinite scroll pages by repeatedly scrolling and waiting
- ✅ Counted dynamically loaded elements after each scroll
- ✅ Prevented element-not-found errors using proper wait strategies
- ✅ Combined waiting techniques with real-world scraping scenarios

- 💭 Notes:
# Major Wins & Architectural Reasoning

## ✅ Major Wins & Architectural Reasoning
* **Strategic Thinking:** Successfully argued why `time.sleep()` is structurally superior for infinite scroll triggers compared to implicit waits, demonstrating conceptual mastery.
* **Real-World Instincts:** Connected the behavior of anti-bot protections (like CAPTCHAs) directly to automated script timing issues.
* **Independent DOM Analysis:** Discovered and analyzed `jscroll-added` classes and specific loading element IDs independently.
* **Best Practices Ownership:** Proactively caught a missing `driver.quit()` execution, demonstrating active responsibility for system resource management.
* **Rapid Self-Correction:** Immediately resolved personal syntax typos involving `range()` and `invisibility_of_element_located` once highlighted.

## 🛠️ Technical Gaps & Clarifications
* **Web vs. Python Layers:** Explicitly separate network concepts like HTTP Status Codes (e.g., `404`, `500`) from local runtime failures like Python Exceptions (e.g., `TimeoutException`).
* **Syntax Discipline:** Reduce syntax guessing (e.g., trying invalid parameters like `range(5, start=1)`).
  * *Next Step:* Consult official documentation or use Python's built-in `help()` tool before running unverified syntax.
* **Element Attributes (The "Input Rule"):** Memorize the structural distinction:
  * `element.text` retrieves visible text bound between HTML opening and closing tags.
  * `element.get_attribute("value")` extracts the actual data typed inside interactive form fields.

## 💡 Mindset & Growth
* **Professional Habits:** Actively building a professional-grade documentation library by requesting explicit `Expected Conditions` (EC) reference material.
* **Momentum:** Successfully scaled personal capabilities from basic, routine tasks up to highly complex engineering challenges through deep conceptual understanding.


## Day 11 - 3/23/26
- ✅ Set up Selenium scripts for handling advanced UI interactions
- ✅ Located and controlled dropdown menus using Selenium’s Select class
- ✅ Selected dropdown options using visible text and value
- ✅ Retrieved and printed all available dropdown options
- ✅ Handled JavaScript alerts (simple, confirmation, and prompt)
- ✅ Switched control to alerts and extracted alert text
- ✅ Accepted and dismissed alerts programmatically
- ✅ Sent input text into prompt alerts and verified results
- ✅ Managed multiple browser windows using window handles
- ✅ Switched between windows and retrieved page details
- ✅ Closed child windows and returned to the original window
- ✅ Automated button clicks and table interactions on a dynamic page
- ✅ Located and interacted with elements using CSS selectors
- ✅ Executed multi-step automation flows with confirmations after each action
- ✅ Combined dropdowns, alerts, and navigation into a complete interaction workflow


- 💭 Notes:
# Major Wins & Technical Evolution

## ✅ Major Wins & Evolution
* **Documentation-First Habit:** Successfully researched and implemented `current_window_handle` and the `Select` class independently, shifting toward self-sufficiency by reading official documentation first.
* **DOM Sharpshooting:** Demonstrated precise inspection skills by accurately distinguishing between dynamic IDs and static class names on complex web pages.
* **Pythonic Maturity:** Instinctively applying advanced language patterns like `enumerate(start=1)` and list slicing `[:3]` to write more concise, readable code.
* **Mental Models:** Solidified understanding of underlying Selenium architecture by connecting the behavior of `driver.current_url` to `driver.current_window_handle`.
* **Stability & Confidence:** Correctly diagnosed server-side issues based on historical experience rather than defaulting to the assumption that personal code was broken.

## ⚠️ Core Technical Growth Areas
* **Comparison Logic:** Solidify the distinct behavioral difference between:
  * `!=` (**Value Comparison**): Evaluates whether two distinct items contain the same value.
  * `is not` (**Identity Comparison**): Evaluates whether two variables point to the exact same object space in memory.
* **Return Value Awareness:** Avoid "chaining" properties onto action methods; remember that execution methods like `.select_by_visible_text()` perform an action but return `None`.
* **Syntax Visualization:** When facing uncertainty about a method structure (like `driver.switch_to.window()`), sketch out the logical path in plain English pseudocode first to resolve mental fog.

## 💡 Professional Refinement
* **Attention to Detail:** Formally noted for proactively cleaning up terminal output formatting without prompting, demonstrating professional code maturity.


## Day 12 - 3/28/26
- ✅ Configured Selenium to run Chrome in headless mode (no GUI)
- ✅ Applied Chrome options for better performance (disable GPU, sandbox, set window size)
- ✅ Launched and verified a headless browser session successfully
- ✅ Navigated to websites and confirmed page loading via title extraction
- ✅ Extracted book data (titles and counts) in headless mode
- ✅ Optimized browser settings to improve scraping speed
- ✅ Disabled images and notifications to reduce resource usage
- ✅ Configured timeouts and implicit waits for stable performance
- ✅ Measured execution time for scraping tasks
- ✅ Scraped multiple pages and tracked data collection progress
- ✅ Calculated total runtime and average time per page
- ✅ Implemented screenshot functionality for full pages
- ✅ Captured element-specific screenshots for targeted data
- ✅ Organized and saved screenshots into a structured folder
- ✅ Built a fast multi-page scraper with performance metrics and CSV export

- 💭 Notes:
# Wins & Technical Growth

## 📈 Wins & Strengths
* **Debugging Logic:** Developing a strong instinct for errors, successfully tracing system logic during selector failures or missing directories instead of guessing.
* **The "Why" Behind Code:** Mastering optimization concepts, with the ability to articulate the benefits of headless mode, disabling images for speed, and specific Selenium wait types.
* **Autonomy:** Independently leveraging search tools to unblock syntax hurdles (e.g., mastering `os.path.join` syntax).

## 🛠️ Areas to Level Up
* **Variable Tracking:** Increasing consciousness of variable scope and naming conventions to avoid mixing up similar collections (e.g., `books` vs. `books_list`).
* **Pattern Retention:** Overcoming the habit of forgetting previously learned functions by establishing a dedicated reference framework.

## 📓 Personal "Quick Reference" List
* **`os.makedirs(path, exist_ok=True)`:** Use this pattern to create nested folder structures safely without crashing if they already exist.
* **`os.path.join()`:** Standardize this method to handle cross-platform file path construction cleanly.
* **`time.time()`:** Utilize this function for measuring script execution speeds and calculating intervals.


## Day 13 - 4/2/26
- ✅ Created structured project folder with scraper.py, monitor.py, config.py, products.json, and price_history.csv
- ✅ Built a centralized config.py to manage Selenium, scraping, and file settings
- ✅ Configured headless mode, waits, timeouts, and browser performance options
- ✅ Defined file paths and scraping intervals inside the configuration file
- ✅ Created products.json with multiple tracked products and selectors
- ✅ Stored product ID, name, URL, and element selectors in JSON format
- ✅ Built a driver setup function using settings from config.py
- ✅ Implemented a single-product scraper that extracts title, price, and timestamp
- ✅ Cleaned and converted price values into numeric format
- ✅ Created a function to scrape all products dynamically from JSON
- ✅ Stored scraped results in a structured list of dictionaries
- ✅ Added error handling to prevent one failure from stopping the script
- ✅ Logged progress with clear success and error messages during scraping
- ✅ Closed the browser properly after scraping completes
- ✅ Tested the script and printed structured product data output


- 💭 Notes:
# New Wins & Technical Growth

## 📈 New Wins & Strengths
* **Mental Models:** Successfully connecting abstract concepts to real-world analogies (e.g., viewing `config.py` as a application "settings menu") to solidify logic.
* **System Thinking:** Developing a solid grasp of DRY (Don’t Repeat Yourself) and modular design, explaining these principles fluently in personal terms.
* **Self-Correction:** Catching and resolving personal naming conflicts (e.g., webdriver variable naming) with minimal prompting.

## 🛠️ Areas to Level Up
* **Variable Lifecycle:** Practicing scope tracing to identify exactly where a variable is initialized and where it falls out of scope, preventing issues with cross-function access.
* **Error Message Literacy:** Utilizing error messages as definitive clues and stepping through logic systematically rather than guessing during a failure.
* **Dynamic Patterns:** Dedicating more practice time to `getattr()` to master dynamic attribute access patterns.

## 📓 Personal "Quick Reference" List
* **`getattr(object, name)`:** Use this built-in function whenever you need to access an object's attribute using a string name.
* **Modular Configs:** Standardize the use of a `config.py` file to house and manage global settings and constants.
* **Scope Check:** Before invoking any variable, explicitly verify: *Is this variable isolated inside a completely different function?*


## Day 14 - 4/6/26
- ✅ Integrated scraper, monitoring, and scheduling into run_monitor.py
- ✅ Imported scraping, monitoring, scheduling, and time modules correctly
- ✅ Built a main function to execute a full price-check cycle
- ✅ Scraped current product prices using the scraper module
- ✅ Saved product data into a historical CSV file
- ✅ Executed monitoring logic to detect price changes and trigger alerts
- ✅ Printed clear progress messages for each check cycle
- ✅ Ran the script once immediately on startup
- ✅ Scheduled automated checks to run at regular intervals
- ✅ Implemented a continuous loop to keep the system running
- ✅ Created a complete README.md with setup, usage, and examples
- ✅ Documented how to add products and configure the system
- ✅ Performed end-to-end testing of scraper, monitor, and automation flow
- ✅ Simulated price drops and verified alert generation
- ✅ Validated full system automation from scraping to alert output

- 💭 Notes:
# New Wins & Technical Growth

## 📈 New Wins & Strengths
* **Logic-Driven Debugging:** Finding silent bugs purely through logical tracing without relying on error messages (e.g., resolving the "save-before-compare" issue).
* **Pattern Synthesis:** Deeply internalizing architectural concepts like DRY, Separation of Concerns, and the `if __name__ == "__main__":` block.
* **Self-Correction (Refinement):** Independently catching and fixing "rookie" mistakes like hardcoded filenames and fieldname mismatches with minimal prompting.

## 🛠️ Areas to Level Up
* **Indentation Literacy:** Increasing precision with the placement of `return` statements, treating Python indentation strictly as logic rather than visual style. 
* **Edge Case Anticipation:** Moving past the "happy path" by proactively evaluating initial states (e.g., how the script behaves on a missing CSV file during the very first run).

## 📓 Personal "Quick Reference" List
* **`pathlib` over strings:** Prioritize the `pathlib` library for more robust, cross-platform file path handling.
* **The "First-Run" Test:** Verify that scripts gracefully handle missing output files or empty directories on execution.
* **Return Check:** Double-check whether a `return` statement belongs inside the loop or immediately after it terminates.


# Week 3 Progress Log

## Day 15 - 4/20/26
- ✅ Connected to a SQLite database and created a local database file
- ✅ Designed and created a table for storing book data
- ✅ Inserted sample data using safe SQL queries with placeholders
- ✅ Committed transactions and verified data persistence
- ✅ Queried database records and displayed results in a readable format
- ✅ Modified scraper to store data in SQLite instead of CSV
- ✅ Inserted multiple scraped records efficiently into the database
- ✅ Queried and displayed the top 5 cheapest books
- ✅ Counted and verified total records stored in the database
- ✅ Designed a multi-table schema (Products, Price History, Alerts)
- ✅ Implemented relationships using foreign keys between tables
- ✅ Inserted and retrieved linked data across multiple tables
- ✅ Executed JOIN queries to combine and analyze related data
- ✅ Built functions for saving price history and retrieving past data
- ✅ Detected price changes and generated alerts using database logic
- ✅ Stored alerts and retrieved historical price trends over time

- 💭 Notes:
# Progress Report & Technical Strengths

## 🧠 Technical Strengths & Mental Models
* **Debugging Instinct:** Successfully identifying edge cases and system failures (e.g., `INSERT OR IGNORE` logic, `lastrowid` issues, and `NOT NULL` constraints) proactively.
* **Mental Models:** Utilizing powerful analogies (e.g., functions as robot parts, cursors as computer mice) to deeply internalize tool behavior over rote memorization.

## 🏛️ Senior Habits & Principles
* **YAGNI (You Ain't Gonna Need It):** Naturally stripping away unnecessary features and bloat (e.g., removing the category field).
* **Separation of Concerns:** Structuring application code logically and cleanly without needing prompts.
* **Code Reuse:** Efficiently leveraging existing scripts (e.g., `scraper.py`) instead of wasting time starting from scratch.

## 🔍 Areas for Growth
* **Mental Simulation:** Focus on manually tracing code execution path and logic flow before hitting the "run" button.
* **State Tracking:** When bugs occur (like rows vs. history confusion), pause and explicitly ask: *What exactly does this variable hold at this specific millisecond?*

## 🏆 Milestones Achieved (5 Sessions)
* **Script Development:** Developed four fully functional, working scripts.
* **Architecture:** Built a complete, operational database-driven application.


## Day 16 - 5/2/26
- ✅ Installed and configured Flask to build a REST API
- ✅ Created a basic Flask app with a root (/) endpoint returning JSON
- ✅ Built an endpoint to return a list of books with count
- ✅ Implemented a dynamic route to retrieve a single book by ID
- ✅ Successfully ran and tested API endpoints in the browser
- ✅ Connected Flask API to SQLite database using helper functions
- ✅ Retrieved database records and returned them as JSON responses
- ✅ Implemented query parameters (limit, min_price, max_price) for filtering
- ✅ Built dynamic SQL queries with safe parameter handling
- ✅ Created an endpoint to return book statistics (avg, min, max, total)
- ✅ Handled errors such as 404 (not found) and invalid requests
- ✅ Integrated scraper functionality into an API endpoint (/api/scrape)
- ✅ Stored scraped data directly into the database via API calls
- ✅ Created advanced endpoints (cheapest books, search by title)
- ✅ Structured all API responses in clean, consistent JSON format
- ✅ Added API documentation at the root endpoint

- 💭 Notes:
# Progress Report & Technical Strengths

## 🛠️ Technical Strengths
* **Independent Debugging:** Successfully reading stack traces and identifying root causes without relying on external hints.
* **Logical Adaptability:** Maintaining composure during shifting logic requirements (e.g., tracing how `MIN(price)` impacts column keys).
* **Edge Case Thinking:** Proactively managing resources (like closing connections) during "unhappy paths" where zero data is returned.

## 📈 Areas for Growth
* **SQL Persistence:** Spend more time wrestling with SQL problems independently before reaching out for assistance.
* **Proactive Validation:** Treat validation and error handling as the absolute first step when constructing new endpoints.

## 🏆 Milestones Achieved (Day 16)
* **Full REST API:** Built a comprehensive system from scratch featuring a scraper, database, filtering, and HTTP status codes.
* **Flask Mastery:** Progressed from zero knowledge to a fully functioning Flask API in a single day.


## Day 17-18 - 5/19/26
- ✅ Created a structured job scraper project with scraper, database, API, config, and documentation files
- ✅ Designed a SQLite database schema for storing job listings and scrape history
- ✅ Implemented helper functions for database initialization and job insertion
- ✅ Prevented duplicate job entries using unique job URLs
- ✅ Built job search functionality with keyword, location, remote-only, and limit filters
- ✅ Scraped real job listings from a live job board website
- ✅ Extracted structured job data (title, company, location, salary, URL)
- ✅ Detected and flagged remote jobs automatically
- ✅ Stored scraped job listings directly into the database
- ✅ Tracked scrape statistics including jobs found and newly added records
- ✅ Built a Flask REST API to expose job listing data
- ✅ Created searchable API endpoints with query parameter filtering
- ✅ Implemented an endpoint to trigger scraping dynamically
- ✅ Generated database statistics through API responses
- ✅ Added CSV export functionality for downloadable job data
- ✅ Created professional project documentation in README.md
- ✅ Documented API endpoints, setup instructions, and usage examples
- ✅ Built a complete real-world job listings aggregation system

- 💭 Notes:
# Personal Feedback Notes

## 🚀 Core Strengths & Mentality
* **Intellectual Confidence:** Strong instinct to question assumptions rather than accepting information at face value (e.g., flagging `scrape_runs` table, SSL note).
* **Pushing Back:** Demonstrated willingness to defend correct conclusions, even against a mentor (e.g., `total_jobs_found` scenario).
* **Ownership:** Moving from "learner" mindset to "builder" mindset; focusing on shipping real projects rather than just tutorials.

## 💻 Technical Growth & Competence
* **Rapid Skill Acquisition:** Developed strong capability in JavaScript, moving from fundamental SQL questions to understanding complex concepts like:
  * HTTP Response Headers
  * In-memory Buffers
  * Fetch Chains
* **Debugging/Refactoring:** Strong initiative in identifying unused components.

## 🔍 Area for Growth (Continuous Improvement)
* **Simplicity Over Complexity:** Watch for the tendency to over-engineer solutions.
* **Actionable Advice:** Before implementing complex logic (conditionals, extra functions), always ask: *What is the simplest thing that could work here?*

## 📈 Overall Trajectory
* Consistent daily practice is paying off.
* The career shift is on track and closer than it feels.


## Day 19-20 - 6/11/26
- ✅ Researched deployment architecture and identified SQLite limitations on Heroku
- ✅ Migrated the project from SQLite to PostgreSQL
- ✅ Integrated Heroku Postgres using DATABASE_URL configuration
- ✅ Created deployment files (requirements.txt, Procfile, runtime.txt)
- ✅ Connected GitHub-based deployment workflow to Heroku
- ✅ Successfully deployed JobHarvest to a live cloud environment
- ✅ Debugged and fixed a psycopg2.extras production error
- ✅ Redesigned database timestamp fields using TIMESTAMPTZ
- ✅ Diagnosed and resolved a production H14 "No web processes running" error
- ✅ Verified live scraping, search, and statistics functionality in production
- ✅ Built and deployed a /health monitoring endpoint
- ✅ Returned application status, timestamp, database status, and version information
- ✅ Diagnosed and fixed a worker boot failure caused by startup database initialization
- ✅ Implemented environment-variable configuration with fallback defaults
- ✅ Configured Heroku Config Vars for production settings
- ✅ Created a standalone scheduled_scraper.py automation script
- ✅ Configured and tested automated scraping with Heroku Scheduler
- ✅ Verified duplicate-job protection during repeated scheduled runs
- ✅ Removed unnecessary verify=False SSL bypass code
- ✅ Successfully operated, tested, and shut down cloud resources responsibly

- 💭 Notes:
# Personal Feedback Notes

---

## ✅ What I'm Doing Well

### Research Instincts
- My go-to move when I hit something unfamiliar is to look it up immediately — this is a professional habit worth keeping.

### Documentation Discipline
- Keeping detailed session logs and bringing them into each new session shows good maturity. This practice is worth continuing and expanding.

### Resilience
- Pushed through multiple setbacks during the deployment process (parts 2–4) without giving up:
  - Broken venv paths
  - Wrong git roots
  - `psycopg2.extras` import error
  - Timestamp type mismatches
  - H14 errors

---

## 🌱 Areas to Grow

### Connecting Concepts Across Sessions
- **Gap:** Learning something in one session and needing it re-explained in the next (e.g., environment variables, why secrets shouldn't be hardcoded).
- **Action:** Build a personal notes system *alongside* session logs to cement concepts permanently. (This file is a step in that direction!)

### Reasoning Before Reaching for Answers
- **Gap:** Sometimes reaching for answers before fully thinking through the problem myself.
- **Reminder:** My best learning moments came from pausing and reasoning independently — e.g., catching the `verify=False` issue, spotting the missing `psycopg2.extras` import.
- **Action:** Before asking for help, try to work through the problem on my own first. Even a few minutes of independent thinking makes a difference.

---

## 🏆 Overall Progress

- Shipped a production PostgreSQL app to the cloud after ~2 months of learning — that's a real milestone.
- I'm progressing faster than I give myself credit for.

---

*Last updated: June 2026*