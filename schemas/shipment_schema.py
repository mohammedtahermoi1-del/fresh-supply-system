from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class ShipmentCreate(BaseModel):
    tracking_number: str
    product_id: int
    quantity: int = Field(..., gt=0)
    destination: str
    recorded_temp: float

class ShipmentResponse(BaseModel):
    id: int
    tracking_number: str
    product_id: int
    quantity: int
    destination: str
    status: str
    recorded_temp: Optional[float]
    created_at: datetime
    class Config:
        from_attributes = True
