from config import RUN_INTERVAL
from scraper import scrape_all_products
from monitor import save_price_history, check_price_drop
import schedule
import time


def main():
    final_results = scrape_all_products()
    for product_results in final_results:
        print(f"Checking for price drops for {product_results['product_name']}.")
        check_price_drop(product_results)
        print(f"{product_results['product_name']} price drop check complete.")
        save_price_history(product_results)

if __name__ == "__main__":
    main()
    schedule.every(RUN_INTERVAL).minutes.do(main)
    while True:
        schedule.run_pending()
        time.sleep(1)
