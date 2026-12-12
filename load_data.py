import os
import pandas as pd
from urllib.parse import quote_plus
from sqlalchemy import create_engine, text

password = input("Enter your MySQL password: ")
engine = create_engine(
    f"mysql+pymysql://root:{quote_plus(password)}@127.0.0.1:3306/olist"
)

# CSV file name -> table name
files = {
    "olist_customers_dataset.csv": "customers",
    "olist_geolocation_dataset.csv": "geolocation",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "order_payments",
    "olist_order_reviews_dataset.csv": "order_reviews",
    "olist_orders_dataset.csv": "orders",
    "olist_products_dataset.csv": "products",
    "olist_sellers_dataset.csv": "sellers",
    "product_category_name_translation.csv": "product_category_name_translation",
}

for csv_name, table in files.items():
    path = os.path.join("data", csv_name)
    df = pd.read_csv(path, dtype=str)  # read everything as text so zip codes keep leading zeros
    with engine.begin() as conn:
        conn.execute(text(f"TRUNCATE TABLE {table}"))  # empty the table first, so re-running is safe
    df.to_sql(table, engine, if_exists="append", index=False, chunksize=5000)
    print(f"Loaded {table}: {len(df)} rows")

print("Done!")