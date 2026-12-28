from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.vendor import Vendor
from app.schemas.vendor import (
    VendorCreate,
    VendorUpdate,
    VendorResponse
)

router = APIRouter(
    prefix="/vendors",
    tags=["Vendors"]
)


# CREATE
@router.post("/", response_model=VendorResponse, status_code=201)
def create_vendor(
    vendor_data: VendorCreate,
    db: Session = Depends(get_db)
):
    vendor = Vendor(**vendor_data.model_dump())

    db.add(vendor)
    db.commit()
    db.refresh(vendor)

    return vendor


# READ ALL
@router.get("/", response_model=list[VendorResponse])
def get_vendors(db: Session = Depends(get_db)):
    return db.query(Vendor).all()


# READ ONE
@router.get("/{vendor_id}", response_model=VendorResponse)
def get_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    vendor = db.get(Vendor, vendor_id)

    if vendor is None:
        raise HTTPException(status_code=404, detail="Vendor not found")

    return vendor


# UPDATE
@router.put("/{vendor_id}", response_model=VendorResponse)
def update_vendor(
    vendor_id: int,
    vendor_data: VendorUpdate,
    db: Session = Depends(get_db)
):
    vendor = db.get(Vendor, vendor_id)

    if vendor is None:
        raise HTTPException(status_code=404, detail="Vendor not found")

    for field, value in vendor_data.model_dump().items():
        setattr(vendor, field, value)

    db.commit()
    db.refresh(vendor)

    return vendor


# DELETE
@router.delete("/{vendor_id}")
def delete_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    vendor = db.get(Vendor, vendor_id)

    if vendor is None:
        raise HTTPException(status_code=404, detail="Vendor not found")

    db.delete(vendor)
    db.commit()

    return {"message": "Vendor deleted successfully"}