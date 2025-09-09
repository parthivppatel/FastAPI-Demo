from fastapi import FastAPI
from app.config.database import engine
from app.models.model import Base
from app.routers.router import router as ship_router
from app.routers.flight import router as flight_router

app = FastAPI(title="FastAPI")
app.include_router(ship_router)
app.include_router(flight_router)

Base.metadata.create_all(bind = engine)

@app.get("/")
def get_home():
    return {"msg" : f"Hello World!"}