
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PredictionRequest(BaseModel):
    features: dict[str, float] = Field(
        ...,
        description="Numerical input features for regression prediction",
        examples=[{"area": 80, "bedrooms": 2, "bathrooms": 1}],
    )


class PredictionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    input_data: dict
    prediction: float
    created_at: datetime


class HealthResponse(BaseModel):
    status: str
    database: str
