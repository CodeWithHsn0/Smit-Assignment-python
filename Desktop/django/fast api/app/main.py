from fastapi import FastAPI

from app.routers import items
from app.db import base
from app.db.session import engine

app = FastAPI(title="FastAPI App")

base.Base.metadata.create_all(bind=engine)
app.include_router(items.router, prefix="/items", tags=["items"])


@app.get("/")
async def root():
    return {"message": "Hello, hasanain!"}
