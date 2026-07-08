from datetime import datetime

from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import ParkingSlotCreate
from crud import (
    create_parking_slot,
    get_all_slots,
    get_slot_by_id
)

Base.metadata.create_all(bind=engine)

app = FastAPI()


def response(
        status_code,
        message,
        error,
        data,
        path
):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post("/parking-slots", status_code=201)
def create_slot(
        parking: ParkingSlotCreate,
        request: Request,
        db: Session = Depends(get_db)
):
    slot = create_parking_slot(db, parking)

    return response(
        201,
        "Thêm vị trí đỗ xe thành công",
        None,
        {
            "id": slot.id,
            "slot_code": slot.slot_code,
            "zone_name": slot.zone_name,
            "max_weight": slot.max_weight,
            "is_available": slot.is_available
        },
        request.url.path
    )


@app.get("/parking-slots")
def get_slots(
        request: Request,
        db: Session = Depends(get_db)
):
    slots = get_all_slots(db)

    data = []

    for slot in slots:
        data.append({
            "id": slot.id,
            "slot_code": slot.slot_code,
            "zone_name": slot.zone_name,
            "max_weight": slot.max_weight,
            "is_available": slot.is_available
        })

    return response(
        200,
        "Lấy danh sách thành công",
        None,
        data,
        request.url.path
    )


@app.get("/parking-slots/{slot_id}")
def get_slot(
        slot_id: int,
        request: Request,
        db: Session = Depends(get_db)
):
    slot = get_slot_by_id(db, slot_id)

    return response(
        200,
        "Lấy thông tin thành công",
        None,
        {
            "id": slot.id,
            "slot_code": slot.slot_code,
            "zone_name": slot.zone_name,
            "max_weight": slot.max_weight,
            "is_available": slot.is_available
        },
        request.url.path
    )





