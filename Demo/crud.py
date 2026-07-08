from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from models import ParkingSlot
from schemas import ParkingSlotCreate


def create_parking_slot(db: Session, parking: ParkingSlotCreate):

    new_slot = ParkingSlot(
        slot_code=parking.slot_code,
        zone_name=parking.zone_name,
        max_weight=parking.max_weight,
        is_available=parking.is_available
    )

    try:
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        return new_slot

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Slot code already exists"
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error"
        )


def get_all_slots(db: Session):
    return db.query(ParkingSlot).all()


def get_slot_by_id(db: Session, slot_id: int):
    slot = db.query(ParkingSlot).filter(
        ParkingSlot.id == slot_id
    ).first()

    if slot is None:
        raise HTTPException(
            status_code=404,
            detail="Parking slot not found"
        )

    return slot