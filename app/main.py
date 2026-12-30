from fastapi import FastAPI

app = FastAPI(
    title="TrendPulse",
    description="Social Media Trend Intelligence Platform",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "TrendPulse",
    }