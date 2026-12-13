
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import text
from sqlalchemy.orm import Session

from database.connection import get_db
from database.models import Prediction
from models.fake_model import predict

from api.schemas import (
    PredictionRequest,
    PredictionResponse,
    HealthResponse,
)

router = APIRouter()


# 1. Health endpoint
@router.get("/health", response_model=HealthResponse)
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed",
        )


# 2. Prediction endpoint
@router.post(
    "/predict",
    response_model=PredictionResponse,
    status_code=201,
)
def create_prediction(
    request: PredictionRequest,
    db: Session = Depends(get_db),
):
    try:
        # Generate fake regression prediction
        result = predict(request.features)

        # Create database record
        new_prediction = Prediction(
            input_data=request.features,
            prediction=result,
        )

        db.add(new_prediction)
        db.commit()
        db.refresh(new_prediction)

        return new_prediction

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not create prediction",
        )


# 3. Past predictions endpoint
@router.get(
    "/past-predictions",
    response_model=list[PredictionResponse],
)
def get_past_predictions(
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    predictions = (
        db.query(Prediction)
        .order_by(Prediction.created_at.desc(), Prediction.id.desc())
        .limit(limit)
        .all()
    )

    return predictions
