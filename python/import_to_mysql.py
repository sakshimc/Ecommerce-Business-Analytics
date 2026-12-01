
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL, text
from getpass import getpass

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

CLEAN = BASE_DIR / "dataset" / "cleaned"

# ==========================================
# 2. MYSQL CONNECTION
# ==========================================

username = input("Enter MySQL username (default root): ").strip() or "root"
password = getpass("Enter MySQL password: ")

url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3307,
    database="ecommerce_analytics"
)

engine = create_engine(
    url,
    pool_pre_ping=True
)

# ==========================================
# 3. DATASETS TO IMPORT
# ==========================================

tables = {
    "fact_orders": "fact_orders.csv",
    "fact_order_items": "fact_order_items.csv",
    "fact_payments": "fact_payments.csv",
    "dim_customers": "dim_customers.csv",
    "dim_products": "dim_products.csv",
    "dim_sellers": "dim_sellers.csv"
}

# ==========================================
# 4. IMPORT CSV FILES INTO MYSQL
# ==========================================

try:

    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    print("\nMySQL connection successful!")

    for table_name, file_name in tables.items():

        file_path = CLEAN / file_name

        print("\n" + "=" * 50)
        print("Importing:", table_name)

        if not file_path.exists():
            print("File not found:", file_path)
            continue

        # Read CSV
        df = pd.read_csv(file_path)

        print("CSV records:", len(df))

        # Import data in batches
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="replace",
            index=False,
            chunksize=2000,
            method=None
        )

        print("Successfully imported:", table_name)

        # Verify imported records
        with engine.connect() as connection:

            count = connection.execute(
                text(f"SELECT COUNT(*) FROM `{table_name}`")
            ).scalar()

        print("MySQL records:", count)

        if count != len(df):
            print("WARNING: Record count mismatch!")

    print("\n" + "=" * 50)
    print("MYSQL IMPORT PROCESS COMPLETED!")
    print("=" * 50)

except Exception as e:

    print("\nIMPORT ERROR:")
    print(e)

finally:
    engine.dispose()
