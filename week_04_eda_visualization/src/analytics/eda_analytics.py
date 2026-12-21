from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv

BASE = Path(__file__).resolve().parents[2]

def main():
    rows = read_csv(BASE / "data" / "processed" / "cardio_clean.csv")
    bps = [float(r["resting_bp"]) for r in rows]
    chols = [float(r["cholesterol"]) for r in rows]

    print("=== CARDIAC HEMODYNAMICS ANALYSIS ===")
    print(f"Patients Analyzed     : {len(rows)}")
    print(f"Average Blood Pressure: {sum(bps)/len(bps):.1f} mmHg")
    print(f"Average Cholesterol   : {sum(chols)/len(chols):.1f} mg/dL")
    print(f"Maximum Cholesterol   : {max(chols):.1f} mg/dL")

if __name__ == "__main__":
    main()
