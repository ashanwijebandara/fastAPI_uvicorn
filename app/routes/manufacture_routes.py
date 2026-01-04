from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.services import manufacture_service
from app.models.manufacture import (
    ManufactureCreate,
    ManufactureUpdate,
    ManufactureResponse
)

router = APIRouter()


# CREATE
@router.post("/", response_model=ManufactureResponse, status_code=status.HTTP_201_CREATED)
def create_manufacture(
    data: ManufactureCreate,
    db: Session = Depends(get_db)
):
    return manufacture_service.create(db, data)


# GET ALL
@router.get("/", response_model=list[ManufactureResponse])
def get_manufactures(db: Session = Depends(get_db)):
    return manufacture_service.get_all(db)


# GET ONE
@router.get("/{manufacture_id}", response_model=ManufactureResponse)
def get_manufacture(manufacture_id: int, db: Session = Depends(get_db)):
    manufacture = manufacture_service.get_one(db, manufacture_id)
    if not manufacture:
        raise HTTPException(status_code=404, detail="Manufacture not found")
    return manufacture


# UPDATE
@router.put("/{manufacture_id}", response_model=ManufactureResponse)
def update_manufacture(
    manufacture_id: int,
    data: ManufactureUpdate,
    db: Session = Depends(get_db)
):
    manufacture = manufacture_service.update(db, manufacture_id, data)
    if not manufacture:
        raise HTTPException(status_code=404, detail="Manufacture not found")
    return manufacture


# DELETE
@router.delete("/{manufacture_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_manufacture(manufacture_id: int, db: Session = Depends(get_db)):
    manufacture = manufacture_service.delete(db, manufacture_id)
    if not manufacture:
        raise HTTPException(status_code=404, detail="Manufacture not found")
