from sqlalchemy import Column, Integer, String, Float, Boolean
from app.database import Base
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from datetime import date
from typing import Optional

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    in_stock = Column(Boolean, default=True)

    manufactures = relationship("Manufacture", back_populates="item")



# Pydantic Schemas
class ItemCreate(BaseModel):
    name: str
    price: float
    in_stock: bool = True

class ItemResponse(ItemCreate):
    id: int

    class Config:
        from_attributes = True
