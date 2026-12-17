import io
from backend.app.services.statistics import calculate_statistics
import pandas as pd
from fastapi import FastAPI, HTTPException, UploadFile

from backend.app.services.profiler import profile_dataset
from backend.app.services.outliers import detect_outliers

app = FastAPI(
    title="InsightFlow AI",
    description="Autonomous AI Data Analyst",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Check whether the API is running."""
    return {
        "status": "healthy",
        "application": "InsightFlow AI",
        "version": app.version,
    }


MAX_FILE_SIZE = 5 * 1024 * 1024


@app.post("/upload")
def upload_dataset(file: UploadFile):
    """Upload and inspect a CSV dataset."""

    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are supported.",
        )

    contents = file.file.read(MAX_FILE_SIZE + 1)

    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File exceeds the 5 MiB limit.",
        )

    try:
        df = pd.read_csv(io.BytesIO(contents))

    except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeError):
        raise HTTPException(
            status_code=400,
            detail="Invalid or empty CSV file.",
        )

    return {
        "filename": file.filename,
        "profile": profile_dataset(df),
        "statistics": calculate_statistics(df),
        "outliers": detect_outliers(df),
    }