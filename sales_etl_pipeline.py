import pandas as pd
import logging
from sqlalchemy import create_engine

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def run_etl_pipeline():
    logging.info("Extracting raw sales data...")
    raw_data = {
        "order_id": list([101, 102, 102, 103, 104, 105]),
        "region": ["Hyderabad", "Bengaluru", "Bengaluru", "Chennai", None, "Hyderabad"],
        "category": ["Electronics", "Clothing", "Clothing", "Electronics", "Home", "Electronics"],
        "sales_amount": [15000, 2500, 2500, None, 4200, 18500],
        "order_date": ["2026-01-10", "2026-01-12", "2026-01-12", "2026-02-05", "2026-02-14", "2026-03-01"]
    }
    df = pd.DataFrame(raw_data)

    logging.info("Transforming and cleaning data...")
    df.drop_duplicates(subset=["order_id"], inplace=True)
    df["region"] = df["region"].fillna("Unknown")
    df["sales_amount"] = df["sales_amount"].fillna(df["sales_amount"].median())
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["month"] = df["order_date"].dt.strftime("%Y-%m")

    logging.info("Loading clean data into SQL database...")
    engine = create_engine("sqlite:///sales_warehouse.db")
    df.to_sql("clean_sales", con=engine, if_exists="replace", index=False)

    summary = df.groupby("region")["sales_amount"].sum().reset_index()
    print("\n--- Clean Sales Summary by Region ---")
    print(summary)
    logging.info("ETL Pipeline executed successfully!")

if __name__ == "__main__":
    run_etl_pipeline()
