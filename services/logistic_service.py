from sqlalchemy.orm import Session
from models.shipment import ShipmentModel
from models.product import ProductModel
from schemas.shipment_schema import ShipmentCreate
from fastapi import HTTPException

class LogisticService:
    @staticmethod
    def create_shipment(db: Session, shipment_data: ShipmentCreate):
        if db.query(ShipmentModel).filter(ShipmentModel.tracking_number == shipment_data.tracking_number).first():
            raise HTTPException(status_code=400, detail="رقم التتبع مستخدم مسبقاً")
        product = db.query(ProductModel).filter(ProductModel.id == shipment_data.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="المنتج غير موجود")
        if product.quantity < shipment_data.quantity:
            raise HTTPException(status_code=400, detail="الكمية غير كافية في المخزون")
        product.quantity -= shipment_data.quantity
        shipment_status = "DAMAGED" if shipment_data.recorded_temp > product.max_temperature else "IN_TRANSIT"
        new_shipment = ShipmentModel(
            tracking_number=shipment_data.tracking_number,
            product_id=shipment_data.product_id,
            quantity=shipment_data.quantity,
            destination=shipment_data.destination,
            status=shipment_status,
            recorded_temp=shipment_data.recorded_temp
        )
        db.add(new_shipment)
        db.commit()
        db.refresh(new_shipment)
        return new_shipment

    @staticmethod
    def track_shipment(db: Session, tracking_number: str):
        shipment = db.query(ShipmentModel).filter(ShipmentModel.tracking_number == tracking_number).first()
        if not shipment:
            raise HTTPException(status_code=404, detail="الشحنة غير موجودة")
        return shipment

    @staticmethod
    def get_damaged_shipments_report(db: Session):
        damaged = db.query(ShipmentModel).filter(ShipmentModel.status == "DAMAGED").all()
        return {"total_damaged_shipments": len(damaged), "shipments": damaged}
