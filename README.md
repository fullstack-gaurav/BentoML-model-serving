# 🚀 BentoML Prediction Service

Customer model prediction service built with BentoML, MLflow, and Docker Compose.

---


## 🏗️ Architecture

```
Orchestration Service
    │  async POST { age, income }
    ▼
BentoML API Server (:3000)
    ├── Pydantic validation
    ├── Preprocessing (scale age + income)
    └── async_run() ──► Model Runner
                              │
                              ▼
                        Prediction + risk_level
                              │
                        back to orchestration Service ✅
```
