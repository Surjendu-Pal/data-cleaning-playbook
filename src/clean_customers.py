from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "customers.csv"
OUTPUT_FILE = ROOT / "data" / "processed" / "customers_clean.csv"


def normalize_email(value):
    if pd.isna(value):
        return ""
    return str(value).strip().lower()


def clean_customers():
    df = pd.read_csv(RAW_FILE)
    df.columns = [column.strip().lower().replace(" ", "_") for column in df.columns]
    df["email"] = df["email"].apply(normalize_email)
    df["city"] = df["city"].fillna("Unknown").str.strip().str.title()
    df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")
    df = df.drop_duplicates(subset=["email"], keep="first")
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)
    return df


if __name__ == "__main__":
    cleaned = clean_customers()
    print(f"Cleaned {len(cleaned)} customer rows")
    print(f"Saved to {OUTPUT_FILE}")