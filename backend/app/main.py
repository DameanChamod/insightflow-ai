from fastapi import FastAPI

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