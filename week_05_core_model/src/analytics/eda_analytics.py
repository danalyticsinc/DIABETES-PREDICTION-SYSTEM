from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv

BASE = Path(__file__).resolve().parents[2]

def main():
    rows = read_csv(BASE / "data" / "processed" / "patients_clean.csv")
    glucoses = [float(r["glucose"]) for r in rows]
    bmis = [float(r["bmi"]) for r in rows]

    print("=== DIABETES CLINICAL EXPLORATORY ANALYSIS ===")
    print(f"Cohort Count      : {len(rows)}")
    print(f"Mean Glucose Level: {sum(glucoses)/len(glucoses):.1f} mg/dL")
    print(f"Mean BMI          : {sum(bmis)/len(bmis):.1f}")

    high_bmi = sum(1 for b in bmis if b >= 30.0)
    print(f"Obese Cohort (BMI>=30): {high_bmi} ({high_bmi/len(rows)*100:.1f}%)")

if __name__ == "__main__":
    main()
