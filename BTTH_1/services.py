from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schemas

def create_warehouse(db: Session, warehouse: schemas.WarehouseCreate):
    try:
        new_warehouse = models.Warehouse(**warehouse.model_dump())

        db.add(new_warehouse)
        db.commit()
        db.refresh(new_warehouse)

        return new_warehouse

    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Create failed")
    
def get_warehouse(db: Session, warehouse_id: int):
    warehouse = db.query(models.Warehouse).filter(
        models.Warehouse.id == warehouse_id
    ).first()

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    return warehouse

def update_package(db: Session,package_id: int,package: schemas.PackageUpdate):
    db_package = db.query(models.Package).filter(
        models.Package.id == package_id
    ).first()

    if not db_package:
        raise HTTPException(
            status_code=404,
            detail="Package not found"
        )

    data = package.model_dump(exclude_unset=True)

    for key, value in data.items():
        setattr(db_package, key, value)

    try:
        db.commit()
        db.refresh(db_package)
        return db_package

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Update failed"
        )
    
def delete_waybill(db: Session,waybill_id: int):
    waybill = db.query(models.Waybill).filter(
        models.Waybill.id == waybill_id
    ).first()

    if not waybill:
        raise HTTPException(
            status_code=404,
            detail="Waybill not found"
        )

    try:
        db.delete(waybill)
        db.commit()

        return {
            "message": "Delete successfully"
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Delete failed"
        )