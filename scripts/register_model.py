"""
register_model.py

Run this once to pull your model from MLflow (or train a dummy one)
and save it into the BentoML local model store.

Usage:
    python scripts/register_model.py --source mlflow   # from MLflow registry
    python scripts/register_model.py --source dummy    # train a dummy model (dev/test)
"""

import argparse
import bentoml


def register_from_mlflow(tracking_uri: str, model_name: str, stage: str = "Production"):
    import mlflow

    mlflow.set_tracking_uri(tracking_uri)
    model = mlflow.sklearn.load_model(f"models:/{model_name}/{stage}")

    saved = bentoml.sklearn.save_model(
        "customer_model",
        model,
        metadata={"source": "mlflow", "stage": stage},
    )
    print(f"✅ Saved from MLflow → BentoML tag: {saved}")


def register_dummy():
    from sklearn.linear_model import LogisticRegression
    import numpy as np

    # Tiny dummy model for dev/testing
    X = np.array([[0.0, 0.5], [1.0, 1.5], [-1.0, -0.5], [2.0, 2.0]])
    y = np.array([0, 1, 0, 1])

    model = LogisticRegression()
    model.fit(X, y)

    saved = bentoml.sklearn.save_model(
        "customer_model",
        model,
        metadata={"source": "dummy"},
    )
    print(f"✅ Saved dummy model → BentoML tag: {saved}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", choices=["mlflow", "dummy"], default="dummy")
    parser.add_argument("--tracking-uri", default="http://localhost:5000")
    parser.add_argument("--model-name", default="customer_model")
    parser.add_argument("--stage", default="Production")
    args = parser.parse_args()

    if args.source == "mlflow":
        register_from_mlflow(args.tracking_uri, args.model_name, args.stage)
    else:
        register_dummy()
