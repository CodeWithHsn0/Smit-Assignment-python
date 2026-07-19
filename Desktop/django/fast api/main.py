from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, hasnain!"}

#@app.get("/items/{item_id}")
#def read_item(item_id: int):
#    return {"item_id": item_id}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None, limit: int = 10):
    return {"item_id": item_id, "q": q, "limit": limit}




class ItemIn(BaseModel):
    name: str
    price: float
    secret_note: str

class ItemOut(BaseModel):
    name: str
    price: float

@app.post("/items/", response_model=ItemOut)
def create_item(item: ItemIn):
    return item   # secret_note gets stripped automatically