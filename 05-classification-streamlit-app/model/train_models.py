"""
Training script for ML Assignment 2 - Credit Card Fraud Classification.

Trains 5 classification models on the Credit Card Fraud Detection dataset
(https://www.kaggle.com/mlg-ulb/creditcardfraud), evaluates each on a held-out
stratified test split, and persists:
  - trained model artifacts (model/*.joblib)
  - the fitted StandardScaler (model/scaler.joblib)
  - the held-out test split, used both for the README comparison table and as
    the sample data users can upload to the Streamlit app (../test_data.csv)
  - a metrics comparison table (model/metrics.csv)

Run from the `05-classification-streamlit-app` folder:
    python model/train_models.py --source-csv /path/to/creditcard.csv
"""

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    matthews_corrcoef,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

RANDOM_STATE = 42
TARGET_COL = "Class"
SCALE_COLS = ["Time", "Amount"]

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE.parent


def build_models():
    return {
        "logistic_regression": LogisticRegression(
            max_iter=1000, class_weight="balanced", random_state=RANDOM_STATE
        ),
        "decision_tree": DecisionTreeClassifier(
            max_depth=8, class_weight="balanced", random_state=RANDOM_STATE
        ),
        "knn": KNeighborsClassifier(n_neighbors=5),
        "naive_bayes": GaussianNB(),
        "random_forest": RandomForestClassifier(
            n_estimators=200,
            max_depth=10,
            class_weight="balanced",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
    }


def evaluate(model, X_test, y_test):
    y_pred = model.predict(X_test)
    if hasattr(model, "predict_proba"):
        y_score = model.predict_proba(X_test)[:, 1]
    else:
        y_score = model.decision_function(X_test)

    return {
        "Accuracy": accuracy_score(y_test, y_pred),
        "AUC": roc_auc_score(y_test, y_score),
        "Precision": precision_score(y_test, y_pred, zero_division=0),
        "Recall": recall_score(y_test, y_pred, zero_division=0),
        "F1": f1_score(y_test, y_pred, zero_division=0),
        "MCC": matthews_corrcoef(y_test, y_pred),
    }


def main(source_csv: str, test_size: float, sample_frac: float):
    df = pd.read_csv(source_csv)
    if sample_frac < 1.0:
        # Optional downsampling of the majority class only, to keep training
        # fast, while preserving every fraud example.
        fraud = df[df[TARGET_COL] == 1]
        non_fraud = df[df[TARGET_COL] == 0].sample(
            frac=sample_frac, random_state=RANDOM_STATE
        )
        df = pd.concat([fraud, non_fraud]).sample(
            frac=1.0, random_state=RANDOM_STATE
        )

    X = df.drop(columns=[TARGET_COL])
    y = df[TARGET_COL].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, stratify=y, random_state=RANDOM_STATE
    )

    scaler = StandardScaler()
    X_train_scaled = X_train.copy()
    X_test_scaled = X_test.copy()
    X_train_scaled[SCALE_COLS] = scaler.fit_transform(X_train[SCALE_COLS])
    X_test_scaled[SCALE_COLS] = scaler.transform(X_test[SCALE_COLS])

    models = build_models()
    results = {}

    for name, model in models.items():
        model.fit(X_train_scaled, y_train)
        results[name] = evaluate(model, X_test_scaled, y_test)
        joblib.dump(model, HERE / f"{name}.joblib")
        print(f"Trained {name}: {results[name]}")

    joblib.dump(scaler, HERE / "scaler.joblib")
    joblib.dump(list(X.columns), HERE / "feature_columns.joblib")

    metrics_df = pd.DataFrame(results).T
    metrics_df.index.name = "Model"
    metrics_df.to_csv(HERE / "metrics.csv")
    print("\nComparison table:\n", metrics_df.round(4))

    # Held-out test split (unscaled, original feature values) becomes the
    # bundled sample/test data for the repo + Streamlit app upload demo.
    test_df = X_test.copy()
    test_df[TARGET_COL] = y_test.values
    test_df.to_csv(PROJECT_DIR / "test_data.csv", index=False)
    print(f"\nSaved test_data.csv with {len(test_df)} rows to {PROJECT_DIR}")

    with open(HERE / "metrics.json", "w") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--source-csv",
        default=str(PROJECT_DIR.parent / "04-decision-tree" / "creditcard.csv"),
        help="Path to the full creditcard.csv (not committed to the repo).",
    )
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument(
        "--sample-frac",
        type=float,
        default=1.0,
        help="Fraction of the majority (non-fraud) class to keep before splitting.",
    )
    args = parser.parse_args()
    main(args.source_csv, args.test_size, args.sample_frac)
