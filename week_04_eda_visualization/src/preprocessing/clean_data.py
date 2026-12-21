from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv, write_csv

BASE = Path(__file__).resolve().parents[2]

def clean_data():
    raw = read_csv(BASE / "data" / "raw" / "cardio_patients.csv")
    cleaned = []
    for r in raw:
        age = max(20.0, float(r["age"]))
        sex = r["sex"].strip().title()
        cp = r["chest_pain_type"].strip().title()
        bp = max(80.0, float(r["resting_bp"]))
        chol = max(100.0, float(r["cholesterol"]))
        hr = max(60.0, min(220.0, float(r["max_hr"])))
        risk = r["heart_risk"].strip()

        cleaned.append({
            "patient_id": r["patient_id"].strip(),
            "name": r["name"].strip(),
            "age": f"{age:.0f}",
            "sex": sex,
            "chest_pain_type": cp,
            "resting_bp": f"{bp:.0f}",
            "cholesterol": f"{chol:.0f}",
            "max_hr": f"{hr:.0f}",
            "heart_risk": risk
        })
    write_csv(BASE / "data" / "processed" / "cardio_clean.csv", cleaned)
    print(f"Wrote {len(cleaned)} cleaned records to data/processed/cardio_clean.csv")

if __name__ == "__main__":
    clean_data()
