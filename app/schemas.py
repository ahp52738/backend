from typing import List
from pydantic import BaseModel, Field, PositiveInt

class Journey(BaseModel):
    from_zone: PositiveInt = Field(..., description="Origin fare zone (positive integer)")
    to_zone: PositiveInt = Field(..., description="Destination fare zone (positive integer)")

class DailyRequest(BaseModel):
    journeys: List[Journey] = Field(..., min_items=1, max_items=20)

class JourneyWithFare(Journey):
    fare: int

class DailyResponse(BaseModel):
    journeys: List[JourneyWithFare]
    total_fare: int
