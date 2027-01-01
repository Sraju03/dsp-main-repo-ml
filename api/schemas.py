
from datetime import datetime
from typing import Union

from pydantic import BaseModel, ConfigDict, Field


class PredictionRequest(BaseModel):
    features: dict[str, Union[float, str]] = Field(
        ...,
        description="Property features including prediction type and numerical inputs",
        examples=[
            {
                "prediction_type": "sale",
                "area": 80.0,
                "bedrooms": 2,
                "bathrooms": 1,
                "property_age": 10,
                "floor": 2,
                "location_code": 1,
            }
        ],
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
