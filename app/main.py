from fastapi import FastAPI
from app.config.database import engine
from app.models.model import Base

app = FastAPI(title="FastAPI")

Base.metadata.create_all(bind = engine)

@app.get("/")
def get_home():
    return {"msg" : f"Hello World!"}