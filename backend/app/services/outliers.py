import pandas as pd

from backend.app.services.statistics import safe_number


def detect_outliers(df: pd.DataFrame) -> dict:
    """Detect potential outliers using the IQR method."""

    numeric_df = df.select_dtypes(include="number")

    results = {}

    for column in numeric_df.columns:
        series = numeric_df[column].dropna()

        if len(series) < 4:
            results[column] = {
                "status": "insufficient_data"
            }
            continue

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)

        iqr = q3 - q1

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        outliers = series[
            (series < lower_bound) |
            (series > upper_bound)
        ]

        results[column] = {
            "status": "completed",
            "lower_bound": safe_number(lower_bound),
            "upper_bound": safe_number(upper_bound),
            "outlier_count": len(outliers),
            "outlier_percentage": round(
                len(outliers) / len(series) * 100, 2
            ),
            "outlier_values": [
                safe_number(value)
                for value in outliers.head(10)
            ],
        }

    return results