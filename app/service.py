import numpy as np
import bentoml
from bentoml.io import JSON
from pydantic import BaseModel, Field

# Load model runner (isolated process)
model_runner = bentoml.sklearn.get("customer_model:latest").to_runner()

# BentoML Service
svc = bentoml.Service("prediction_service", runners=[model_runner])


# ---------- Schemas ----------

class CustomerInput(BaseModel):
    age: int = Field(..., ge=18, le=100, description="Customer age")
    income: float = Field(..., gt=0, description="Annual income")


class PredictionOutput(BaseModel):
    prediction: float
    risk_level: str
    model_version: str


# ---------- Preprocessing ----------

def preprocess(age: int, income: float) -> np.ndarray:
    """Scale age and income features."""
    age_scaled = (age - 30) / 10
    income_scaled = income / 100_000
    return np.array([[age_scaled, income_scaled]])


# ---------- API ----------

@svc.api(
    input=JSON(pydantic_model=CustomerInput),
    output=JSON(pydantic_model=PredictionOutput),
)
async def predict(input_data: CustomerInput) -> PredictionOutput:
    features = preprocess(input_data.age, input_data.income)

    # Non-blocking async call to runner
    prediction = await model_runner.predict.async_run(features)

    risk_level = "high" if prediction[0] > 0.7 else "low"

    return PredictionOutput(
        prediction=float(prediction[0]),
        risk_level=risk_level,
        model_version=bentoml.sklearn.get("customer_model:latest").tag.version,
    )
