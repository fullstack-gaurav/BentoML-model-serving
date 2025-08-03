"""
tests/test_service.py

Run with: pytest tests/
"""

import numpy as np
import pytest


# ---------- Unit: preprocessing ----------

def test_preprocess_output_shape():
    from app.service import preprocess

    result = preprocess(age=30, income=50_000)
    assert result.shape == (1, 2)


def test_preprocess_scaling():
    from app.service import preprocess

    result = preprocess(age=30, income=100_000)
    assert result[0][0] == pytest.approx(0.0)   # (30-30)/10
    assert result[0][1] == pytest.approx(1.0)   # 100000/100000


# ---------- Integration: HTTP ----------

def test_predict_endpoint():
    """Requires the service to be running locally on port 3000."""
    import httpx

    response = httpx.post(
        "http://localhost:3000/predict",
        json={"age": 35, "income": 75000},
    )
    assert response.status_code == 200

    data = response.json()
    assert "prediction" in data
    assert "risk_level" in data
    assert data["risk_level"] in ("high", "low")


def test_healthcheck():
    import httpx

    response = httpx.get("http://localhost:3000/healthz")
    assert response.status_code == 200
