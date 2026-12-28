from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv, write_csv

BASE = Path(__file__).resolve().parents[2]

def clean_data():
    raw = read_csv(BASE / "data" / "raw" / "patients.csv")
    cleaned = []
    for r in raw:
        # Impute zero physiological values to population medians
        glucose = float(r["glucose"]) if float(r["glucose"]) > 0 else 115.0
        bmi = float(r["bmi"]) if float(r["bmi"]) > 0 else 28.0
        age = max(18.0, float(r["age"]))
        bp = float(r["blood_pressure"]) if float(r["blood_pressure"]) > 0 else 72.0
        insulin = max(0.0, float(r["insulin"]))
        outcome = r["outcome"].strip()

        cleaned.append({
            "patient_id": r["patient_id"].strip(),
            "name": r["name"].strip(),
            "glucose": f"{glucose:.1f}",
            "bmi": f"{bmi:.1f}",
            "age": f"{age:.0f}",
            "blood_pressure": f"{bp:.1f}",
            "insulin": f"{insulin:.1f}",
            "outcome": outcome
        })
    write_csv(BASE / "data" / "processed" / "patients_clean.csv", cleaned)
    print(f"Wrote {len(cleaned)} cleaned records to data/processed/patients_clean.csv")

if __name__ == "__main__":
    clean_data()
