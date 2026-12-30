
import os
import joblib
import pandas as pd
import numpy as np

# Locate model directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "airsense_optimized_hgb_pipeline.joblib"
)

# Expected model features
FEATURE_COLUMNS = [
    "PM2.5", "PM10", "NO", "NO2", "NOx", "NH3",
    "CO", "SO2", "O3", "Benzene", "Toluene", "Xylene",
    "Year", "Month", "Day", "DayOfWeek", "City", "Season"
]

NUMERICAL_FEATURES = FEATURE_COLUMNS[:16]
CATEGORICAL_FEATURES = ["City", "Season"]

# Load model
model = joblib.load(MODEL_PATH)


def predict_aqi(input_data):

    input_df = pd.DataFrame(input_data).copy()

    missing = [
        col for col in FEATURE_COLUMNS
        if col not in input_df.columns
    ]

    extra = [
        col for col in input_df.columns
        if col not in FEATURE_COLUMNS
    ]

    if missing:
        raise ValueError(f"Missing features: {missing}")

    if extra:
        raise ValueError(f"Unexpected features: {extra}")

    input_df = input_df[FEATURE_COLUMNS]

    for col in NUMERICAL_FEATURES:

        input_df[col] = pd.to_numeric(
            input_df[col],
            errors="raise"
        )

        values = input_df[col].to_numpy(
            dtype=float,
            na_value=np.nan
        )

        if np.isinf(values).any():
            raise ValueError(
                f"Infinite values detected in {col}"
            )

    for col in CATEGORICAL_FEATURES:

        if input_df[col].dropna().empty:
            raise ValueError(
                f"Categorical feature {col} cannot be entirely missing"
            )

    predictions = model.predict(input_df)

    return pd.DataFrame({
        "City": input_df["City"].values,
        "Predicted_AQI": predictions
    }, index=input_df.index)
