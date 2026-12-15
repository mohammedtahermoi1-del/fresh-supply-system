from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.product_schema import ProductCreate, ProductResponse
from services.inventory_service import InventoryService
from services.auth_service import require_roles

router = APIRouter()

@router.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db), current_user=Depends(require_roles(["admin", "manager"]))):
    return InventoryService.register_product(db, product)

@router.get("/products/{product_id}/audit")
def audit_product_temperature(product_id: int, current_temp: float, db: Session = Depends(get_db)):
    return InventoryService.audit_storage_conditions(db, product_id, current_temp)

@router.get("/damage-report")
def get_inventory_damage_report(db: Session = Depends(get_db)):
    return InventoryService.get_damage_report(db)
