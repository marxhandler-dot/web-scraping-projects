# 📊 Dynamic Price Tracker (Selenium-Based)

---

## 1. Project Overview

This project is a **dynamic price monitoring system** that tracks product prices from websites and detects significant price drops.

### 🔍 What It Does

- Scrapes product data (title & price) using Selenium  
- Stores historical price data in a CSV file  
- Compares current prices with previous records  
- Detects price drops and triggers alerts  
- Runs automatically at scheduled intervals  

### 🎯 Problem It Solves

Manually checking prices is time-consuming and inefficient. This project:

- Automates price tracking  
- Helps identify deals instantly  
- Keeps a history of price changes for analysis  

---

## 2. Setup Instructions

### 📦 Install Dependencies

Make sure you have Python installed, then run:

```
pip install selenium schedule
```

---

### ⚙️ Configure the Environment

Update your configuration in:

`config.py`

#### Key Settings:

- `HEADLESS` → Run browser invisibly (True/False)  
- `RUN_INTERVAL` → How often the script runs (minutes)  
- `PRICE_DROP_THRESHOLD` → % drop required to trigger alert  

#### File Paths:

- `PRODUCT_LIST_FILE`  
- `PRICE_HISTORY_FILE`  
- `ALERTS_FILE`  

---

## 3. How to Add Products

### 📝 Edit `products.json`

Each product must follow this structure:

```json
{
  "id": 1,
  "name": "Product Name",
  "url": "https://example.com/product",
  "price_selector": "price_class",
  "price_selector_type": "CLASS_NAME",
  "title_selector": "h1",
  "title_selector_type": "TAG_NAME"
}
```

---

### 🔎 How to Find Selectors

1. Open the product page in your browser  
2. Right-click → **Inspect**  
3. Locate:
   - Product title  
   - Product price  

4. Identify:
   - Selector value (class, tag, id, etc.)  
   - Selector type (e.g., `CLASS_NAME`, `TAG_NAME`)  

#### Example:

```html
<p class="price_color">
```

- Selector: `"price_color"`  
- Type: `"CLASS_NAME"`  

---

## 4. How to Run the Project

### ▶️ Run the Main File

```
python run_monitor.py
```

---

### ⚙️ What Happens When It Runs

- Loads all products from `products.json`  
- Launches a headless browser  
- Scrapes each product’s:
  - Title  
  - Price  
- Compares current price with previous records  
- Detects price drops  
- Saves:
  - Price history → CSV  
  - Alerts → CSV  
- Repeats every configured interval  

#### Internal Structure

- Scraping logic → `scraper.py`  
- Monitoring logic → `monitor.py`  
- Scheduler & runner → `run_monitor.py`  

---

## 5. Example Output

### 🖥️ Sample Console Output

```
✓ Scraped: A Light in the Attic
Checking for price drops for A Light in the Attic.
Drop detected: 40.00%
Alert! Price dropped more than 35%
alerts.csv has been saved successfully.
A Light in the Attic price drop check complete.
```

---

### 🚨 Example Alert Format

Saved inside `alerts.csv`:

```
04/06/26 10:30 AM ALERT: A Light in the Attic dropped from 50.00 to 30.00 40.00% drop
```

---

## 💡 Final Notes

- Uses **Selenium automation** to handle dynamic websites  
- Runs continuously using a scheduler  
- Designed to be **scalable** — simply add more products to `products.json`  
