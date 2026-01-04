from app.models.manufacture import Manufacture, ManufactureCreate, ManufactureUpdate
from sqlalchemy.orm import Session, joinedload

def get_all(db: Session):
    return db.query(Manufacture).all()


def get_one(db: Session, manufacture_id: int):
    return (
        db.query(Manufacture)
        .options(joinedload(Manufacture.item))  
        .filter(Manufacture.id == manufacture_id)
        .first()
    )


def create(db: Session, data: ManufactureCreate):
    manufacture = Manufacture(**data.model_dump())
    db.add(manufacture)
    db.commit()
    db.refresh(manufacture)
    return manufacture


def update(db: Session, manufacture_id: int, data: ManufactureUpdate):
    manufacture = get_one(db, manufacture_id)
    if not manufacture:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(manufacture, field, value)

    db.commit()
    db.refresh(manufacture)
    return manufacture


def delete(db: Session, manufacture_id: int):
    manufacture = get_one(db, manufacture_id)
    if not manufacture:
        return None

    db.delete(manufacture)
    db.commit()
    return manufacture
