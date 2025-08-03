# 🚀 BentoML Prediction Service

Customer risk prediction service built with BentoML, MLflow, and Docker Compose.

---

## 📁 Project Structure

```
bentoml-prediction-service/
├── app/
│   └── service.py          # BentoML service (preprocessing + prediction)
├── scripts/
│   └── register_model.py   # Save model into BentoML store
├── tests/
│   └── test_service.py     # Unit + integration tests
├── bentofile.yaml          # BentoML build config
├── docker-compose.yml      # Full stack (MLflow + Postgres + BentoML)
├── requirements.txt
└── .env.example
```

---

## ⚙️ Setup

```bash
# 1. Clone & install
pip install -r requirements.txt

# 2. Copy and fill env vars
cp .env.example .env

# 3. Register model into BentoML store
#    Option A: dummy model (dev/test)
python scripts/register_model.py --source dummy

#    Option B: from MLflow
python scripts/register_model.py --source mlflow \
  --tracking-uri http://localhost:5000 \
  --model-name customer_model \
  --stage Production
```

---

## 🏃 Run Locally

```bash
bentoml serve app/service.py:svc --reload
```
Service available at: `http://localhost:3000`

---

## 🐳 Run with Docker Compose

```bash
# 1. Build BentoML Docker image
bentoml build
bentoml containerize prediction_service:latest

# 2. Start full stack
docker-compose up
```

| Service | URL |
|---|---|
| BentoML Prediction API | http://localhost:3000 |
| MLflow UI | http://localhost:5000 |

---

## 📡 API Usage

### POST `/predict`

```bash
curl -X POST http://localhost:3000/predict \
  -H "Content-Type: application/json" \
  -d '{"age": 35, "income": 75000}'
```

**Response:**
```json
{
  "prediction": 0.82,
  "risk_level": "high",
  "model_version": "v1"
}
```

### GET `/healthz`
```bash
curl http://localhost:3000/healthz
```

---

## 🔄 Deploying a New Model Version

```bash
# 1. Train & register new model in MLflow
# 2. Promote to Production in MLflow UI (localhost:5000)
# 3. Re-register into BentoML
python scripts/register_model.py --source mlflow --stage Production

# 4. Rebuild and restart
bentoml build
bentoml containerize prediction_service:latest
docker-compose restart prediction-service
```

---

## 🧪 Tests

```bash
pytest tests/
```

---

## 🏗️ Architecture

```
DE Service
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
                        back to DE Service ✅
```
