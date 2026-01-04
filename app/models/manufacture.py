from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from pydantic import BaseModel
from datetime import date
from typing import Optional

class Manufacture(Base):
    __tablename__ = "manufacture"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("items.id"))
    name = Column(String(250))
    date = Column(Date)

    item = relationship("Item", back_populates="manufactures")



# ---------- Pydantic Schemas ----------
class ItemResponse(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool

    class Config:
        from_attributes = True


class ManufactureResponse(BaseModel):
    id: int
    name: Optional[str]
    date: Optional[date]
    item: Optional[ItemResponse]  

    class Config:
        from_attributes = True

class ManufactureCreate(BaseModel):
    item_id: Optional[int]
    name: Optional[str]
    date: Optional[date]


class ManufactureUpdate(BaseModel):
    item_id: Optional[int] = None
    name: Optional[str] = None
    date: Optional[date] = None



