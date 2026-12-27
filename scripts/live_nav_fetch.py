"""Fetch the latest NAV history for selected schemes from the public mfapi.in API."""
from pathlib import Path
import requests
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "data" / "raw"
FUNDS = {
    "HDFC_TOP_100": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841",
}

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print("Fetching NAV history from mfapi.in")
    for name, code in FUNDS.items():
        try:
            response = requests.get(f"https://api.mfapi.in/mf/{code}", timeout=30)
            response.raise_for_status()
            records = response.json().get("data", [])
            if not records:
                print(f"No records returned for {name} ({code}).")
                continue
            frame = pd.DataFrame(records)
            target = OUTPUT_DIR / f"{code}_{name}_live.csv"
            frame.to_csv(target, index=False)
            print(f"Saved {len(frame):,} records: {target.relative_to(BASE_DIR)}")
        except requests.RequestException as exc:
            print(f"Request failed for {name} ({code}): {exc}")
        except (ValueError, KeyError) as exc:
            print(f"Unexpected API response for {name} ({code}): {exc}")
    print("NAV fetch finished. Review the generated CSV files before replacing curated datasets.")

if __name__ == "__main__":
    main()
