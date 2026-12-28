from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))

def predict_diabetes_risk(glucose: float, bmi: float, age: float, bp: float, insulin: float):
    # Clinical risk index formulation
    score = 0.0
    score += (glucose / 100.0) * 45.0
    score += (bmi / 25.0) * 30.0
    score += (age / 50.0) * 15.0
    score += (bp / 80.0) * 10.0

    risk_pct = max(5.0, min(98.0, round(score - 45.0, 1)))

    if risk_pct >= 65.0:
        tier = "High Risk"
        badge = "badge-danger"
        advice = "Immediate HbA1c test and endocrinologist consultation recommended."
    elif risk_pct >= 40.0:
        tier = "Pre-Diabetic / Moderate Risk"
        badge = "badge-warning"
        advice = "Low glycemic diet, daily aerobic exercise, and glucose monitoring advised."
    else:
        tier = "Low / Normal Risk"
        badge = "badge-success"
        advice = "Healthy metabolic indicators. Maintain balanced nutrition."

    return {
        "risk_percentage": risk_pct,
        "risk_tier": tier,
        "badge": badge,
        "clinical_advice": advice
    }

def main():
    print("=== Diabetes Clinical Risk Assessment CLI ===")
    glucose = float(input("Fasting Glucose in mg/dL (e.g. 135): ") or 135)
    bmi = float(input("Body Mass Index (e.g. 31.5): ") or 31.5)
    age = float(input("Patient Age (e.g. 48): ") or 48)
    bp = float(input("Diastolic Blood Pressure (e.g. 80): ") or 80)
    insulin = float(input("Serum Insulin (e.g. 90): ") or 90)

    res = predict_diabetes_risk(glucose, bmi, age, bp, insulin)
    print(f"\nRisk Assessment: {res['risk_percentage']}% ({res['risk_tier']})")
    print(f"Advisory: {res['clinical_advice']}")

if __name__ == "__main__":
    main()
