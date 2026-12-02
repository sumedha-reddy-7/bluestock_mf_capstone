
from pathlib import Path
import pandas as pd

# Location of your raw data folder
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"

def load_all():
    """Load all 10 provided CSV files."""
    files = sorted(RAW.glob("[01][0-9]_*.csv"))
    if len(files) != 10:
        raise FileNotFoundError(f"Expected 10 CSVs, found {len(files)}")
    return {f.stem: pd.read_csv(f) for f in files}

if __name__ == "__main__":
    # Load and inspect all datasets
    data = load_all()

    for name, df in data.items():
        print(f"\n=== {name} ===")
        print("Rows, columns:", df.shape)
        print(df.dtypes)
        print(df.head())
        print("Empty values:", df.isna().sum().sum())
        print("Duplicate rows:", df.duplicated().sum())

    fm = data["01_fund_master"]
    nav = data["02_nav_history"]

    # Explore the fund master
    for col in ["fund_house", "category", "sub_category", "risk_category"]:
        print(f"\n{col}:", fm[col].unique())

    # Check whether every fund has NAV history
    missing = set(fm["amfi_code"]) - set(nav["amfi_code"])

    report = (
        f"Funds: {len(fm)}\n"
        f"Codes missing in NAV history: {sorted(missing) or 'None'}\n"
    )

    report_folder = RAW.parents[1] / "reports"
    report_folder.mkdir(parents=True, exist_ok=True)
    (report_folder / "data_quality.txt").write_text(report)

    print(report)
