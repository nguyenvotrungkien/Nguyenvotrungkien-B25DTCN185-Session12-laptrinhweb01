from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from schema import ShipmentUpdate
import service

app = FastAPI()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@app.put("/shipments/{shipment_id}")
def update_shipment(
    shipment_id: int,
    shipment_update: ShipmentUpdate,
    db: Session = Depends(get_db)
):
    shipment = service.update_shipment_service(db,shipment_id,shipment_update)
    return {
        "message": "Cập nhật đơn giao hàng thành công",
        "data": shipment
    }