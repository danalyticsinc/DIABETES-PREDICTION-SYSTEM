from pathlib import Path
from utils.csv_tools import read_csv

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "patients.csv"

def main():
    rows = read_csv(DATA_PATH)
    print(f"Loaded {len(rows)} patient diagnostic records.")
    glucoses = [float(r["glucose"]) for r in rows]
    print(f"Average Blood Glucose: {sum(glucoses)/len(glucoses):.1f} mg/dL")
    diabetic_count = sum(1 for r in rows if r["outcome"] == "1")
    print(f"Known Positive Cases: {diabetic_count} ({diabetic_count/len(rows)*100:.1f}%)")

if __name__ == '__main__':
    main()
