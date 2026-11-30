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

    # Remove rows without a date or fund code, and repeated rows
    df = df.dropna(subset=["amfi_code", "date"])
    df = df.drop_duplicates(subset=["amfi_code", "date"])

    # A NAV of 0 or less is invalid, so treat it as empty
    df.loc[df["nav"] <= 0, "nav"] = float("nan")

    # For each fund, add missing days and copy the previous NAV
    funds = []
    for code, g in df.groupby("amfi_code"):
        g = g.set_index("date").sort_index()
        all_days = pd.date_range(g.index.min(), g.index.max(), name="date")
        g = g.reindex(all_days)
        g["amfi_code"] = code
        g["nav"] = g["nav"].ffill()
        funds.append(g.reset_index())

    clean = pd.concat(funds, ignore_index=True).dropna(subset=["nav"])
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