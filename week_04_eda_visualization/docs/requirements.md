# Requirement Analysis - Heart Disease Prediction System

## Problem Statement
Cardiovascular disease is the leading global cause of mortality. Automated risk scoring enables clinical triage, directing high-risk cardiac patients to immediate ECG and angiographic follow-ups.

## Functional Requirements
1. Ingest cardiac patient clinical records (age, sex, chest pain type, resting BP, cholesterol, max HR).
2. Cleanse and validate cardiovascular markers (Cholesterol: 100-500 mg/dL, BP: 70-220 mm Hg).
3. Compute cardiac risk index and categorical alert tiers.
4. Expose FastAPI endpoints for patient records and cardiac risk prediction.
5. Provide a cardiologist triage and screening dashboard.
