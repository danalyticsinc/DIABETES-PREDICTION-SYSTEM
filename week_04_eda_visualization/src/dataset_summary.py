from pathlib import Path
from utils.csv_tools import read_csv

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "cardio_patients.csv"

def main():
    rows = read_csv(DATA_PATH)
    print(f"Loaded {len(rows)} cardiology patient records.")
    chols = [float(r["cholesterol"]) for r in rows]
    print(f"Mean Cholesterol: {sum(chols)/len(chols):.1f} mg/dL")
    high_chols = sum(1 for c in chols if c > 240)
    print(f"Patients with elevated cholesterol (>240 mg/dL): {high_chols}")

if __name__ == '__main__':
    main()
