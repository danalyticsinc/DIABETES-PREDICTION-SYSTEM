# Requirement Analysis - Diabetes Prediction System

## Problem Statement
Type-2 diabetes is often asymptomatic in its early stages. Early risk assessment using common clinical biomarkers allows for preventative lifestyle modifications before chronic organ damage occurs.

## Functional Requirements
1. Ingest patient diagnostic profiles (glucose, BMI, age, BP, insulin, outcome).
2. Cleanse and validate clinical ranges (Glucose: 50-300 mg/dL, BMI: 15-50).
3. Compute weighted clinical risk scoring index.
4. Expose FastAPI endpoints for patient records and risk classification.
5. Provide a patient-friendly risk diagnostic dashboard.
