import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "expenses.csv"
OUTPUT_FILE = BASE_DIR / "clean.csv"
CHART_FILE = BASE_DIR / "category_totals.png"

# Expected categories
EXPECTED_CATEGORIES = ["Food", "Travel", "Stationery"]


def clean_expenses():

    print("=" * 50)
    print("       EXPENSE DATA CLEANING PROJECT")
    print("=" * 50)

    # 1. Read original dataset
    df = pd.read_csv(INPUT_FILE)

    if df.empty:
        raise ValueError("Error: The expense table is empty.")

    required_columns = {"transaction_id", "category", "amount"}

    if not required_columns.issubset(df.columns):
        raise ValueError("Error: Required columns are missing.")

    original_rows = len(df)
    missing_before = df["amount"].isna().sum()

    print("\nORIGINAL DATA INFORMATION")
    print("Original rows:", original_rows)
    print("Missing amounts:", missing_before)

    # 2. Convert amount to numeric
    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    )

    # 3. Identify and remove duplicate transaction IDs
    duplicate_count = df.duplicated(
        subset=["transaction_id"]
    ).sum()

    print("Duplicate transactions:", duplicate_count)

    df = df.drop_duplicates(
        subset=["transaction_id"],
        keep="first"
    ).copy()

    # 4. Handle all-missing amounts
    if df["amount"].isna().all():
        raise ValueError(
            "Error: All expense amounts are missing. "
            "Cannot calculate median."
        )

    # 5. Impute missing amounts using median
    median_amount = np.median(df["amount"].dropna())

    df["amount_was_imputed"] = df["amount"].isna()

    df["amount"] = df["amount"].fillna(median_amount)

    print("Median used for imputation: Rs.", median_amount)

    # 6. Check unexpected categories
    unexpected = sorted(
        set(df["category"].dropna()) - set(EXPECTED_CATEGORIES)
    )

    if unexpected:
        print("WARNING: Unexpected categories found:", unexpected)
        print("They will be retained in the category totals.")

    # 7. Save cleaned data
    df.to_csv(OUTPUT_FILE, index=False)

    # 8. Calculate category-wise totals
    category_totals = df.groupby(
        "category", dropna=False
    )["amount"].sum()

    print("\nCATEGORY-WISE EXPENSE TOTALS")
    print(category_totals)

    # 9. Generate bar chart
    plt.figure(figsize=(8, 5))

    category_totals.plot(
        kind="bar",
        edgecolor="black"
    )

    plt.title("College Club - Category-wise Expenses")
    plt.xlabel("Expense Category")
    plt.ylabel("Total Expenses (Rs.)")
    plt.xticks(rotation=0)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    plt.savefig(CHART_FILE, dpi=300)
    plt.close()

    # 10. Final summary
    print("\nCLEANING SUMMARY")
    print("Original rows:", original_rows)
    print("Cleaned rows:", len(df))
    print("Removed duplicates:", duplicate_count)
    print("Imputed amounts:", missing_before)
    print("Total expenses: Rs.", df["amount"].sum())

    print("\nGenerated files:")
    print("1. clean.csv")
    print("2. category_totals.png")

    print("\nExpense cleaning completed successfully!")


if __name__ == "__main__":
    try:
        clean_expenses()
    except (ValueError, FileNotFoundError) as error:
        print("\n", error)
