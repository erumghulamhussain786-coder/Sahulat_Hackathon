import pandas as pd

REQUIRED_COLUMNS = ["payment_id", "booking_id", "method",
                    "amount_pkr", "paid_at", "is_flagged_fraud"]

METHOD_MAP = {
    "jazz cash": "JazzCash",
    "jazzcash": "JazzCash",
    "easypaisa": "Easypaisa",
    "card": "Card",
    "cash on service": "Cash on Service",
    "raast": "Raast",
    "sahulat wallet": "Sahulat Wallet",
}


def load_data(path):
    """Read the CSV safely. Returns a table, or None if something is wrong."""
    try:
        df = pd.read_csv(path)
    except FileNotFoundError:
        print("Error: file not found ->", path)
        return None
    except pd.errors.EmptyDataError:
        print("Error: file is empty ->", path)
        return None
    except Exception as e:
        print("Error: could not read file:", e)
        return None

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        print("Error: these columns are missing:", missing)
        return None
    if len(df) == 0:
        print("Error: file has no rows")
        return None
    return df


def clean_method(series):
    """Make payment method names consistent."""
    stripped = series.astype(str).str.strip()
    mapped = stripped.str.lower().map(METHOD_MAP)
    return mapped.fillna(stripped)          # unknown names stay as they are


def clean_amount(series):
    """Turn text amounts like '3510 PKR' into numbers. Bad values become NaN."""
    text = (series.astype(str)
            .str.upper()
            .str.replace("PKR", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.strip())
    numbers = pd.to_numeric(text, errors="coerce")
    return numbers.where(numbers > 0)       # zero or negative -> NaN


def clean_dataframe(df):
    print("Rows at start:", len(df))

    # Step 1: duplicates
    before = len(df)
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset="payment_id")
    print("Step 1 - Duplicates removed:", before - len(df))

    # Step 2: method names
    print("Step 2 - Methods before:", df["method"].nunique(), "unique names")
    df["method"] = clean_method(df["method"])
    print("         Methods after:", df["method"].nunique(), "unique names")

    # Step 3: amounts
    bad_before = pd.to_numeric(df["amount_pkr"], errors="coerce").isna().sum()
    df["amount_pkr"] = clean_amount(df["amount_pkr"])
    print("Step 3 - Text amounts before:", bad_before,
          "| unreadable after:", df["amount_pkr"].isna().sum())
    before = len(df)
    df = df.dropna(subset=["amount_pkr"])
    print("         Rows dropped for bad amount:", before - len(df))

    # Step 4: dates
    df["paid_at"] = pd.to_datetime(df["paid_at"], errors="coerce")
    before = len(df)
    df = df.dropna(subset=["paid_at"])
    print("Step 4 - Rows dropped for invalid date:", before - len(df))

    # Step 5: outliers (flag, do not delete)
    q1 = df["amount_pkr"].quantile(0.25)
    q3 = df["amount_pkr"].quantile(0.75)
    limit = q3 + 3 * (q3 - q1)
    df["is_outlier"] = df["amount_pkr"] > limit
    print("Step 5 - Outlier limit:", limit,
          "| flagged:", df["is_outlier"].sum())

    print("Rows at end:", len(df))
    return df


def main():
    df = load_data("data/payments_messy.csv")
    if df is None:
        print("Stopped: could not load data.")
        return
    df = clean_dataframe(df)
    try:
        df.to_csv("output/payments_clean.csv", index=False)
        print("Saved to output/payments_clean.csv")
    except Exception as e:
        print("Error: could not save file:", e)


if __name__ == "__main__":
    main()