from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers.product_router import router as product_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title= "API with FastAPI + SQLite",
    description= "Simple API for product registration",
    version= "1.0.0",
)

@app.get("/", )
def get_web():
    return "Hello world!"

app.include_router(product_router)