# System Architecture - Heart Disease Prediction System

```
[Cardiovascular CSV] ---> [Hemodynamic Normalizer] ---> [Framingham Cardiac Risk Engine]
                                                                  |
                                                                  v
[Cardiology Triage UI] <---> [FastAPI Endpoints (/predict-cardio-risk)]
```
