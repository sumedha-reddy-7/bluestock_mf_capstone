from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"


def clean_nav():
    df = pd.read_csv(RAW / "02_nav_history.csv")
    print("Before:", df.shape)

    # Convert text to proper dates and numbers
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

    # Remove invalid dates, fund codes and NAV values
    df = df.dropna(subset=["amfi_code", "date", "nav"])
    df = df[df["nav"] > 0]

    # Remove repeated records
    df = df.drop_duplicates(subset=["amfi_code", "date"])

    # Sort records by fund code and date
    clean = df.sort_values(["amfi_code", "date"])

    clean = clean[["amfi_code", "date", "nav"]]
    clean.to_csv(OUT / "clean_nav.csv", index=False)

    print("After:", clean.shape)


def clean_transactions():
    df = pd.read_csv(RAW / "08_investor_transactions.csv")
    print("Transactions before:", df.shape)
    df = df.drop_duplicates()

    # Make spellings consistent
    names = {"sip": "SIP", "lumpsum": "Lumpsum", "lump sum": "Lumpsum",
             "redemption": "Redemption"}
    text = df["transaction_type"].astype(str).str.strip()
    df["transaction_type"] = text.str.lower().map(names).fillna(text)
    df["kyc_status"] = df["kyc_status"].astype(str).str.strip().str.title()

    # Fix date and amount types
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")
    df["amount_inr"] = pd.to_numeric(df["amount_inr"], errors="coerce")

    # Keep only valid rows
    valid = (
        df["transaction_date"].notna()
        & (df["amount_inr"] > 0)
        & df["transaction_type"].isin(["SIP", "Lumpsum", "Redemption"])
        & df["kyc_status"].isin(["Verified", "Pending"])
    )
    print("Invalid rows removed:", (~valid).sum())
    df = df[valid]

    df.to_csv(OUT / "clean_transactions.csv", index=False)
    print("Transactions after:", df.shape)

if __name__ == "__main__":
    clean_nav()
    clean_transactions()