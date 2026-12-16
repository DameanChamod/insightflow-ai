import pandas as pd


def profile_dataset(df: pd.DataFrame) -> dict:
    """Generate a data quality profile for a DataFrame."""

    rows, columns = df.shape

    missing_values = df.isna().sum()

    missing_percentage = (
        (missing_values / rows * 100).round(2)
        if rows > 0
        else missing_values.astype(float)
    )

    return {
        "rows": rows,
        "columns": columns,
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": int(missing_values.sum()),
        "missing_per_column": missing_values.to_dict(),
        "missing_percentage": missing_percentage.to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "unique_values": df.nunique().to_dict(),
        "memory_usage_bytes": int(
            df.memory_usage(deep=True).sum()
        ),
    }