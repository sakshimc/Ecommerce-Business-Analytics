
# ============================================================
# E-COMMERCE BUSINESS ANALYTICS
# STEP 1: DATA LOADING, CLEANING AND TRANSFORMATION
# Dataset: Brazilian E-commerce (Olist)
# ============================================================

import pandas as pd
import numpy as np
from pathlib import Path
import os

# ------------------------------------------------------------
# 1. SET PROJECT PATHS
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

RAW = BASE_DIR / "dataset" / "raw"
CLEAN = BASE_DIR / "dataset" / "cleaned"

CLEAN.mkdir(parents=True, exist_ok=True)

print("=" * 60)
print("E-COMMERCE DATA CLEANING STARTED")
print("=" * 60)


# ------------------------------------------------------------
# 2. LOAD DATASETS
# ------------------------------------------------------------

customers = pd.read_csv(RAW / "olist_customers_dataset.csv")
orders = pd.read_csv(RAW / "olist_orders_dataset.csv")
order_items = pd.read_csv(RAW / "olist_order_items_dataset.csv")
payments = pd.read_csv(RAW / "olist_order_payments_dataset.csv")
reviews = pd.read_csv(RAW / "olist_order_reviews_dataset.csv")
products = pd.read_csv(RAW / "olist_products_dataset.csv")
sellers = pd.read_csv(RAW / "olist_sellers_dataset.csv")
categories = pd.read_csv(RAW / "product_category_name_translation.csv")

print("\nAll datasets loaded successfully!")

datasets = {
    "Customers": customers,
    "Orders": orders,
    "Order Items": order_items,
    "Payments": payments,
    "Reviews": reviews,
    "Products": products,
    "Sellers": sellers,
    "Categories": categories
}

for name, df in datasets.items():
    print(f"{name}: {df.shape[0]} rows, {df.shape[1]} columns")


# ------------------------------------------------------------
# 3. EXPLORE DATASETS
# ------------------------------------------------------------

print("\n========== DATASET INFORMATION ==========")

print("\nOrders Information:")
orders.info()

print("\nMissing Values in Orders:")
print(orders.isnull().sum())

print("\nDuplicate Records:")
print(orders.duplicated().sum())

print("\nStatistical Summary:")
print(orders.describe(include="all"))

print("\nOrder Status Distribution:")
print(orders["order_status"].value_counts())


# ------------------------------------------------------------
# 4. REMOVE DUPLICATE RECORDS
# ------------------------------------------------------------

customers = customers.drop_duplicates(subset="customer_id")
orders = orders.drop_duplicates(subset="order_id")
products = products.drop_duplicates(subset="product_id")
sellers = sellers.drop_duplicates(subset="seller_id")

print("\nDuplicate records removed!")


# ------------------------------------------------------------
# 5. CONVERT DATE COLUMNS
# ------------------------------------------------------------

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(
        orders[col], errors="coerce"
    )

order_items["shipping_limit_date"] = pd.to_datetime(
    order_items["shipping_limit_date"],
    errors="coerce"
)

print("Date columns converted successfully!")


# ------------------------------------------------------------
# 6. STANDARDIZE TEXT DATA
# ------------------------------------------------------------

orders["order_status"] = (
    orders["order_status"]
    .str.lower()
    .str.strip()
)

payments["payment_type"] = (
    payments["payment_type"]
    .str.lower()
    .str.strip()
)

print("Text data standardized!")


# ------------------------------------------------------------
# 7. TRANSLATE PRODUCT CATEGORIES
# ------------------------------------------------------------

products = products.merge(
    categories,
    on="product_category_name",
    how="left",
    validate="many_to_one"
)

products["product_category_name_english"] = (
    products["product_category_name_english"]
    .fillna(products["product_category_name"])
    .fillna("unknown")
)

print("Product categories translated!")


# ------------------------------------------------------------
# 8. CREATE PAYMENT SUMMARY
# ------------------------------------------------------------

payment_summary = (
    payments.groupby("order_id")
    .agg(
        payment_total=("payment_value", "sum"),
        payment_installments=("payment_installments", "max"),
        payment_methods=("payment_type", "nunique")
    )
    .reset_index()
)

print("Payment summary created!")


# ------------------------------------------------------------
# 9. CREATE REVIEW SUMMARY
# ------------------------------------------------------------

review_summary = (
    reviews.groupby("order_id")
    .agg(
        avg_review_score=("review_score", "mean"),
        review_count=("review_score", "count")
    )
    .reset_index()
)

print("Review summary created!")


# ------------------------------------------------------------
# 10. CREATE PRODUCT-LEVEL FACT TABLE
# ------------------------------------------------------------

items = order_items.merge(
    products[
        [
            "product_id",
            "product_category_name_english"
        ]
    ],
    on="product_id",
    how="left",
    validate="many_to_one"
)

items["product_category_name_english"] = (
    items["product_category_name_english"]
    .fillna("unknown")
)

# Calculate item revenue including freight

items["item_total"] = (
    items["price"] + items["freight_value"]
)

print("Product-level data prepared!")


# ------------------------------------------------------------
# 11. CREATE ORDER-LEVEL SUMMARY
# ------------------------------------------------------------

order_summary = (
    items.groupby("order_id")
    .agg(
        total_items=("order_item_id", "count"),
        total_revenue=("item_total", "sum")
    )
    .reset_index()
)

print("Order summary created!")


# ------------------------------------------------------------
# 12. CREATE FACT ORDERS TABLE
# ------------------------------------------------------------

fact_orders = (
    orders
    .merge(
        order_summary,
        on="order_id",
        how="left",
        validate="one_to_one"
    )
    .merge(
        payment_summary,
        on="order_id",
        how="left",
        validate="one_to_one"
    )
    .merge(
        review_summary,
        on="order_id",
        how="left",
        validate="one_to_one"
    )
)

fact_orders["total_items"] = (
    fact_orders["total_items"].fillna(0)
)

fact_orders["total_revenue"] = (
    fact_orders["total_revenue"].fillna(0)
)

fact_orders["payment_total"] = (
    fact_orders["payment_total"].fillna(0)
)

fact_orders["payment_methods"] = (
    fact_orders["payment_methods"].fillna(0)
)

fact_orders["payment_installments"] = (
    fact_orders["payment_installments"].fillna(0)
)

fact_orders["review_count"] = (
    fact_orders["review_count"].fillna(0)
)

print("Fact orders table created!")


# ------------------------------------------------------------
# 13. CREATE FACT ORDER ITEMS TABLE
# ------------------------------------------------------------

fact_order_items = items[
    [
        "order_id",
        "order_item_id",
        "product_id",
        "seller_id",
        "shipping_limit_date",
        "price",
        "freight_value",
        "item_total",
        "product_category_name_english"
    ]
].copy()

print("Fact order items table created!")


# ------------------------------------------------------------
# 14. CREATE FACT PAYMENTS TABLE
# ------------------------------------------------------------

fact_payments = payments[
    [
        "order_id",
        "payment_sequential",
        "payment_type",
        "payment_installments",
        "payment_value"
    ]
].copy()

print("Fact payments table created!")


# ------------------------------------------------------------
# 15. CREATE CUSTOMER DIMENSION TABLE
# ------------------------------------------------------------

dim_customers = customers[
    [
        "customer_id",
        "customer_unique_id",
        "customer_city",
        "customer_state"
    ]
].copy()

print("Customer dimension table created!")


# ------------------------------------------------------------
# 16. CREATE PRODUCT DIMENSION TABLE
# ------------------------------------------------------------

dim_products = products[
    [
        "product_id",
        "product_category_name_english",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]
].copy()

print("Product dimension table created!")


# ------------------------------------------------------------
# 17. CREATE SELLER DIMENSION TABLE
# ------------------------------------------------------------

dim_sellers = sellers[
    [
        "seller_id",
        "seller_city",
        "seller_state"
    ]
].copy()

print("Seller dimension table created!")


# ------------------------------------------------------------
# 18. EXPORT CLEANED DATASETS
# ------------------------------------------------------------

tables = {
    "fact_orders": fact_orders,
    "fact_order_items": fact_order_items,
    "fact_payments": fact_payments,
    "dim_customers": dim_customers,
    "dim_products": dim_products,
    "dim_sellers": dim_sellers
}

for name, df in tables.items():

    file_path = CLEAN / f"{name}.csv"

    df.to_csv(
        file_path,
        index=False
    )

    print(f"Exported: {file_path.name}")


# ------------------------------------------------------------
# 19. DATA VALIDATION
# ------------------------------------------------------------

print("\n========== DATA VALIDATION ==========")

for name, df in tables.items():

    print(f"\nTable: {name}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Duplicate Rows:", df.duplicated().sum())
    print("Missing Values:", df.isnull().sum().sum())


# ------------------------------------------------------------
# 20. FINAL BUSINESS SUMMARY
# ------------------------------------------------------------

print("\n========== BUSINESS SUMMARY ==========")

print(
    "Total Orders:",
    fact_orders["order_id"].nunique()
)

print(
    "Total Customers:",
    dim_customers["customer_unique_id"].nunique()
)

print(
    "Total Products:",
    dim_products["product_id"].nunique()
)

print(
    "Total Sellers:",
    dim_sellers["seller_id"].nunique()
)

print(
    "Total Revenue:",
    round(fact_order_items["item_total"].sum(), 2)
)

print(
    "Average Order Value:",
    round(
        fact_order_items.groupby("order_id")["item_total"]
        .sum().mean(),
        2
    )
)

print("\n" + "=" * 60)
print("DATA CLEANING AND TRANSFORMATION COMPLETED!")
print("All 6 cleaned datasets exported successfully!")
print("=" * 60)

