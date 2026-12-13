
from fastapi import FastAPI

from api.routes import router

app = FastAPI(
    title="DSP Prediction API",
    description="Regression prediction API with PostgreSQL storage",
    version="1.0.0",
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "DSP Prediction API is running",
        "docs": "/docs",
    }
