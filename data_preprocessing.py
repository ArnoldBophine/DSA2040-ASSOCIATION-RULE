import pandas as pd
from pathlib import Path

DATA_PATH = Path("data.csv")
OUTPUT_BASKET = Path("basket_matrix.csv")

def main() -> None:
    df = pd.read_csv(DATA_PATH)

    print("\n=== Source snapshot ===")
    print(df.head())

    print("\n=== Missing values per column ===")
    print(df.isna().sum())

    numeric_cols = df.select_dtypes(include="number").columns
    if not numeric_cols.empty:
        medians = df[numeric_cols].median()
        df[numeric_cols] = df[numeric_cols].fillna(medians)
        print("\n=== Numeric medians used for imputation ===")
        print(medians)

    print("\n=== Missing values after median imputation ===")
    print(df.isna().sum())

    duplicate_count = df.duplicated().sum()
    print(f"\nDuplicate rows: {duplicate_count}")

    numeric_cols = df.select_dtypes(include="number").columns
    if numeric_cols.empty:
        print("\nNo numeric columns for outlier detection.")
    else:
        print("\n=== Outlier summary (IQR method) ===")
        outlier_info = []
        for col in numeric_cols:
            q1 = df[col].quantile(0.25)
            q3 = df[col].quantile(0.75)
            iqr = q3 - q1
            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr
            outliers = df[(df[col] < lower) | (df[col] > upper)][col]
            outlier_info.append((col, len(outliers)))
            print(f"{col}: {len(outliers)} potential outliers")
        if not any(count for _, count in outlier_info):
            print("No potential outliers detected with this heuristic.")

    df_clean = df.dropna()
    df_clean = df_clean.drop_duplicates()

    print("\n=== Cleaned snapshot ===")
    print(df_clean.head())
    print(f"Rows after cleaning: {len(df_clean)} (from {len(df)})")

    required_cols = {"CLASSNBR", "COURSE"}
    missing_required = required_cols - set(df_clean.columns)
    if missing_required:
        raise ValueError(
            f"Cannot build basket matrix; missing columns: {', '.join(sorted(missing_required))}"
        )

    df_clean["value"] = 1
    basket = (
        df_clean
        .pivot_table(
            index="CLASSNBR",
            columns="COURSE",
            values="value",
            fill_value=0,
            aggfunc="max",
        )
        .astype(int)
    )

    print("\n=== Basket matrix preview ===")
    print(basket.head())

    basket.to_csv(OUTPUT_BASKET)
    print(f"\nBasket matrix saved to {OUTPUT_BASKET.resolve()}")

if __name__ == "__main__":
    main()
