# System Architecture - Diabetes Prediction System

```
[Diagnostic Health CSV] ---> [Clinical Validation & Sanitization] ---> [Risk Classifier Engine]
                                                                              |
                                                                              v
[Health Worker / Patient UI] <---> [FastAPI Endpoints (/predict-risk)]
```
