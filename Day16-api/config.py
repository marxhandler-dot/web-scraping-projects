HEADLESS = True
IMPLICIT_WAIT = 10
PAGE_LOAD_TIME_OUT = 30

RUN_INTERVAL = 1
PRICE_DROP_THRESHOLD = 35

PRODUCT_LIST_FILE = "products.json"
PRICE_HISTORY_FILE = "price_history.csv"
ALERTS_FILE = "alerts.csv"

CHROME_OPTIONS = ["--headless", "--disable-gpu", "--no-sandbox", "--window-size=1920,1080"]

PERFORMANCE_PREFERENCE = {"profile.managed_default_content_settings.images": 2,
                          "profile.default_content_setting_values.notifications": 2}