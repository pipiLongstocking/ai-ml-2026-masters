"""
ML Assignment 2 - Interactive classification demo (Streamlit).

Loads pre-trained models for the Credit Card Fraud Detection dataset and lets
a user upload a CSV of test data, pick a model, and inspect its evaluation
metrics, confusion matrix, and classification report.
"""

from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    matthews_corrcoef,
    precision_score,
    recall_score,
    roc_auc_score,
)

HERE = Path(__file__).resolve().parent
MODEL_DIR = HERE / "model"
TARGET_COL = "Class"
SCALE_COLS = ["Time", "Amount"]

MODEL_FILES = {
    "Logistic Regression": "logistic_regression.joblib",
    "Decision Tree": "decision_tree.joblib",
    "K-Nearest Neighbors": "knn.joblib",
    "Naive Bayes (Gaussian)": "naive_bayes.joblib",
    "Random Forest (Ensemble)": "random_forest.joblib",
}

st.set_page_config(page_title="Credit Card Fraud Classifier", layout="wide")


@st.cache_resource
def load_artifacts():
    scaler = joblib.load(MODEL_DIR / "scaler.joblib")
    feature_columns = joblib.load(MODEL_DIR / "feature_columns.joblib")
    models = {name: joblib.load(MODEL_DIR / fname) for name, fname in MODEL_FILES.items()}
    return scaler, feature_columns, models


@st.cache_data
def load_default_test_data():
    return pd.read_csv(HERE / "test_data.csv")


def preprocess(df: pd.DataFrame, scaler, feature_columns: list) -> pd.DataFrame:
    X = df[feature_columns].copy()
    X[SCALE_COLS] = scaler.transform(X[SCALE_COLS])
    return X


def compute_metrics(y_true, y_pred, y_score) -> dict:
    return {
        "Accuracy": accuracy_score(y_true, y_pred),
        "AUC": roc_auc_score(y_true, y_score),
        "Precision": precision_score(y_true, y_pred, zero_division=0),
        "Recall": recall_score(y_true, y_pred, zero_division=0),
        "F1 Score": f1_score(y_true, y_pred, zero_division=0),
        "MCC": matthews_corrcoef(y_true, y_pred),
    }


def predict(model, X):
    y_pred = model.predict(X)
    y_score = model.predict_proba(X)[:, 1] if hasattr(model, "predict_proba") else model.decision_function(X)
    return y_pred, y_score


scaler, feature_columns, models = load_artifacts()

st.title("Credit Card Fraud - Classification Model Explorer")
st.markdown(
    "Compare **Logistic Regression, Decision Tree, KNN, Naive Bayes, and Random "
    "Forest** classifiers trained on the [Credit Card Fraud Detection]"
    "(https://www.kaggle.com/mlg-ulb/creditcardfraud) dataset (anonymized, "
    "PCA-transformed transaction features)."
)

# --- Sidebar: data upload + model selection -------------------------------
st.sidebar.header("1. Test Data")
uploaded_file = st.sidebar.file_uploader(
    "Upload test data CSV (same schema as test_data.csv)", type=["csv"]
)

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.sidebar.success(f"Loaded {len(data)} rows from upload.")
else:
    data = load_default_test_data()
    st.sidebar.info(f"Using bundled test_data.csv ({len(data)} rows).")

st.sidebar.header("2. Model Selection")
model_name = st.sidebar.selectbox("Choose a classifier", list(MODEL_FILES.keys()))
compare_all = st.sidebar.checkbox("Compare all 5 models", value=False)

has_labels = TARGET_COL in data.columns
missing_cols = [c for c in feature_columns if c not in data.columns]

st.subheader("Preview of Test Data")
st.dataframe(data.head(10), use_container_width=True)

if missing_cols:
    st.error(
        f"Uploaded CSV is missing required feature columns: {missing_cols}. "
        "Please upload a CSV with the same schema as test_data.csv."
    )
    st.stop()

X = preprocess(data, scaler, feature_columns)
y_true = data[TARGET_COL].astype(int) if has_labels else None


def render_single_model(name: str):
    model = models[name]
    y_pred, y_score = predict(model, X)

    st.subheader(f"Results - {name}")

    if has_labels:
        metrics = compute_metrics(y_true, y_pred, y_score)
        cols = st.columns(len(metrics))
        for col, (metric_name, value) in zip(cols, metrics.items()):
            col.metric(metric_name, f"{value:.4f}")

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Confusion Matrix**")
            cm = confusion_matrix(y_true, y_pred)
            fig, ax = plt.subplots(figsize=(4, 3.5))
            sns.heatmap(
                cm, annot=True, fmt="d", cmap="Blues", ax=ax,
                xticklabels=["Legit (0)", "Fraud (1)"],
                yticklabels=["Legit (0)", "Fraud (1)"],
            )
            ax.set_xlabel("Predicted")
            ax.set_ylabel("Actual")
            st.pyplot(fig)

        with c2:
            st.markdown("**Classification Report**")
            report = classification_report(y_true, y_pred, output_dict=True, zero_division=0)
            st.dataframe(pd.DataFrame(report).T.round(4), use_container_width=True)
    else:
        st.warning("Uploaded data has no 'Class' column, so evaluation metrics can't be computed. Showing predictions only.")
        preview = data.copy()
        preview["Predicted_Class"] = y_pred
        preview["Fraud_Probability"] = y_score
        st.dataframe(preview.head(50), use_container_width=True)


if compare_all:
    st.subheader("Model Comparison on Uploaded Test Data")
    if not has_labels:
        st.warning("Comparison table requires a 'Class' column in the uploaded data.")
    else:
        rows = {}
        for name in MODEL_FILES:
            y_pred, y_score = predict(models[name], X)
            rows[name] = compute_metrics(y_true, y_pred, y_score)
        comparison_df = pd.DataFrame(rows).T.round(4)
        st.dataframe(comparison_df, use_container_width=True)

        fig, ax = plt.subplots(figsize=(9, 4))
        comparison_df.plot(kind="bar", ax=ax)
        ax.set_ylabel("Score")
        ax.set_title("Metric Comparison Across Models")
        ax.legend(loc="lower right", fontsize=8)
        plt.xticks(rotation=20)
        st.pyplot(fig)

    st.divider()

render_single_model(model_name)
