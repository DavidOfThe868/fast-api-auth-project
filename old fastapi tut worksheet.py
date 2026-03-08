from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

class ItemResponse(BaseModel):
    item_id: int
    name: str

@app.get("/items/{item_id}",response_model=ItemResponse)
def get_item_filtered(item_id:int):
    return{"item_id":item_id,"name":"laptop", "price":999.99}

@app.get("/item/{item_id}")
def get_item(item_id: int):
    if item_id > 100:
        raise HTTPException(status_code= 404, detail="item not found")
    return{"item_id":item_id,"name":"sample item"}

@app.post("/items")
def create_items(item:Item):
    return {"item created":item}

@app.put("/item/{item_id}")
def update_item(item_id:int,item:Item):
    return{"item_id":item_id,"updated_item":item}

@app.delete("/item/{item_id}")
def delete_item(item_id: int):
    return{'message': f"item {item_id} deleted"}

@app.get("/")
def read_root():
    return {"message":"hello world!"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}

@app.get("/users")
def get_users():
    return{"users": ["Alice","Bob", "charlie"]}

@app.get("/search")
def search_items(name:str, price:int = 0):
    return{"name":name,"price":price}