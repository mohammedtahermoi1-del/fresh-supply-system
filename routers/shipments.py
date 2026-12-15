from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.shipment_schema import ShipmentCreate, ShipmentResponse
from services.logistic_service import LogisticService
from services.auth_service import require_roles

router = APIRouter()

@router.post("/", response_model=ShipmentResponse)
def create_shipment(shipment: ShipmentCreate, db: Session = Depends(get_db), current_user=Depends(require_roles(["admin", "manager", "staff"]))):
    return LogisticService.create_shipment(db, shipment)

@router.get("/track/{tracking_number}", response_model=ShipmentResponse)
def track_shipment(tracking_number: str, db: Session = Depends(get_db)):
    return LogisticService.track_shipment(db, tracking_number)

@router.get("/damage-report")
def damaged_shipments_report(db: Session = Depends(get_db)):
    return LogisticService.get_damaged_shipments_report(db)
