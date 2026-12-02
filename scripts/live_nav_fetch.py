
from pathlib import Path
import pandas as pd
import requests

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
CODES = [125497, 119551, 120503, 118632, 119092, 120841]

for code in CODES:
    try:
        # Ask the website for this fund's data
        r = requests.get(f"https://api.mfapi.in/mf/{code}", timeout=30)
        r.raise_for_status()
        js = r.json()

        # Turn it into a table and save it
        df = pd.DataFrame(js["data"])
        df["amfi_code"] = code
        df["scheme_name"] = js["meta"]["scheme_name"]
        df.to_csv(RAW / f"nav_{code}.csv", index=False)
        print(code, js["meta"]["scheme_name"], len(df), "rows")
    except (requests.RequestException, KeyError, ValueError) as e:
        print(f"Failed for {code}: {e}")
