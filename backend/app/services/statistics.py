import math

import pandas as pd


def safe_number(value: float) -> float | None:
    """Convert statistical results into JSON-safe numbers."""

    if pd.isna(value) or not math.isfinite(value):
        return None

    return round(float(value), 4)


def calculate_statistics(df: pd.DataFrame) -> dict:
    """Calculate descriptive statistics for numerical columns."""

    numeric_df = df.select_dtypes(include="number")

    statistics = {}

    for column in numeric_df.columns:
        series = numeric_df[column].dropna()

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)

        statistics[column] = {
            "count": int(series.count()),
            "mean": safe_number(series.mean()),
            "median": safe_number(series.median()),
            "min": safe_number(series.min()),
            "max": safe_number(series.max()),
            "variance": safe_number(series.var()),
            "std_deviation": safe_number(series.std()),
            "q1": safe_number(q1),
            "q3": safe_number(q3),
            "iqr": safe_number(q3 - q1),
            "skewness": safe_number(series.skew()),
        }

    return statistics