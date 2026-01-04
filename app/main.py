from fastapi import FastAPI
from app.database import engine
from app.models import item
from app.routes.item_routes import router as item_router
from app.routes.manufacture_routes import router as manufacture_router
# Create tables
item.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI + PostgreSQL")

app.include_router(item_router, prefix="/items", tags=["Items"])
app.include_router(manufacture_router,prefix="/manufactures",tags=["Manufacture"])

@app.get("/")
def root():
    return {"message": "FastAPI with PostgreSQL 🚀"}
