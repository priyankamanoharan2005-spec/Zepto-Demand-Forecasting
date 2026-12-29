import pandas as pd
import re


def clean_data(input_path="data/raw_daily_sales.csv",
               output_path="data/clean_daily_sales.csv"):
    """Clean raw daily sales data and save the cleaned CSV."""

    df = pd.read_csv(input_path)

    # Remove exact duplicate rows
    df = df.drop_duplicates()

    # Standardize SKU identifiers
    df["sku_id"] = df["sku_id"].astype(str).str.strip().str.upper()

    # Convert sales values above 1000 to missing
    df["units_sold"] = pd.to_numeric(df["units_sold"], errors="coerce")
    df.loc[df["units_sold"] > 1000, "units_sold"] = pd.NA

    # Extract numeric price values
    df["price_inr"] = (
        df["selling_price"]
        .astype(str)
        .str.replace(r"[^\d]", "", regex=True)
    )
    df["price_inr"] = pd.to_numeric(df["price_inr"], errors="coerce")

    # Keep only the final required columns
    df = df[["sale_date", "sku_id", "units_sold", "price_inr"]]

    df.to_csv(output_path, index=False)

    print("Cleaned dataset saved:", output_path)
    print("Shape:", df.shape)
    print("Distinct SKUs:", df["sku_id"].nunique())
    print("Missing units_sold:", df["units_sold"].isna().sum())
    print("Missing price_inr:", df["price_inr"].isna().sum())


if __name__ == "__main__":
    clean_data()
