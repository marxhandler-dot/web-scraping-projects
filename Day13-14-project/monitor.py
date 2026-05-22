from config import PRICE_DROP_THRESHOLD, PRICE_HISTORY_FILE, ALERTS_FILE
import csv
from datetime import datetime
from pathlib import Path

def save_price_history(product_results):
    field_names = "product_id", "product_name", "price", "time_stamp"
    file_path = Path(PRICE_HISTORY_FILE)
    if file_path.is_file():
        with open(PRICE_HISTORY_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=field_names)
            writer.writerow(product_results)
    
    else:
        with open(PRICE_HISTORY_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=field_names)
            writer.writeheader()
            writer.writerow(product_results)

def check_price_drop(product_results):
    try:
        with open(PRICE_HISTORY_FILE, "r") as f:
            rows = list(csv.DictReader(f))
            for row in reversed(rows):
                if row["product_name"] == product_results["product_name"]:
                    prev_price = float(row["price"])
                    curr_price = product_results["price"]
                    if  prev_price > curr_price:
                        percentage_drop = ((prev_price - curr_price)/prev_price) * 100
                        print(f"Drop detected: {percentage_drop:.2f}%")
                        if percentage_drop >= PRICE_DROP_THRESHOLD:
                            print(f"Alert! Price dropped more than {PRICE_DROP_THRESHOLD}%")
                            with open(ALERTS_FILE, "a", newline="", encoding="utf-8") as file:
                                file.write(f"{product_results['time_stamp']} ALERT: {product_results['product_name']} dropped from {prev_price} to {curr_price} {percentage_drop:.2f}% drop\n")
                            print(f"{ALERTS_FILE} has been saved successfully.")

                        else:
                            print(f"The current price drop did not reach the {PRICE_DROP_THRESHOLD} threshold.")
                    else:
                        print("No drop detected (price stayed the same or increased).")

                    return
    except FileNotFoundError:
        print("No CSV files were detected.")
