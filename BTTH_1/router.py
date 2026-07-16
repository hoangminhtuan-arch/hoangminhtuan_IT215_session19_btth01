from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

import schemas
import services
from database import get_db

router = APIRouter()

@router.post(
    "/warehouses",
    response_model=schemas.WarehouseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_warehouse(
    warehouse: schemas.WarehouseCreate,
    db: Session = Depends(get_db)
):
    return services.create_warehouse(db, warehouse)

@router.get(
    "/warehouses/{warehouse_id}",
    response_model=schemas.WarehouseDetailResponse
)
def get_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    return services.get_warehouse(db, warehouse_id)

@router.patch(
    "/packages/{package_id}",
    response_model=schemas.PackageResponse
)
def update_package(
    package_id: int,
    package: schemas.PackageUpdate,
    db: Session = Depends(get_db)
):
    return services.update_package(db, package_id, package)

@router.delete("/waybills/{waybill_id}")
def delete_waybill(
    waybill_id: int,
    db: Session = Depends(get_db)
):
    return services.delete_waybill(db, waybill_id)