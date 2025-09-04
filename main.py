from fastapi import FastAPI, HTTPException, Query, Path
from pymongo import MongoClient

app = FastAPI()

uri = "mongodb+srv://admin:pass@cluster0.akmxuag.mongodb.net/?appName=Cluster0"
client = MongoClient(uri)
db = client.todo_db
collection = db["Inventory"]

@app.get("/get_item/{item_id}")
async def get_item(item_id: int = Path(..., description="The ID of the item you like to view")):
    item = collection.find_one({"_id": item_id})
    if item:
        return item
    else:
        raise HTTPException(status_code=404, detail="Item not found")

@app.get("/get_by_name")
async def get_item_by_name(name: str = Query(None, description="Name of the item to search", max_length=15)):
    if name:
        item = collection.find_one({"name": name})
        if item:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.get("/get_all_items")
async def get_all_items():
    items = []
    for item in collection.find():
        items.append(item)
    return items

@app.post("/create_item/{item_id}")
async def create_item(item_id: int, name: str = Query(..., max_length=15), price: float = Query(..., ge=0), brand: str = Query(...)):
    if collection.find_one({"_id": item_id}):
        raise HTTPException(status_code=404, detail="Item already exists")
    
    item_data = {"_id": item_id, "name": name, "price": price, "brand": brand}
    collection.insert_one(item_data)
    return {"message": "Item created successfully", "item_id": item_id, "name": name, "price": price, "brand": brand}

@app.put("/update_item/{item_id}")
async def update_item(item_id: int, name: str = Query(None, max_length=15), price: float = Query(None, ge=0), brand: str = Query(None)):
    existing_item = collection.find_one({"_id": item_id})
    if existing_item:
        update_data = {}
        if name:
            update_data["name"] = name
        if price is not None:
            update_data["price"] = price
        if brand:
            update_data["brand"] = brand
        
        collection.update_one({"_id": item_id}, {"$set": update_data})
        return {"message": "Item updated successfully"}
    else:
        raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/delete_item/{item_id}")
async def delete_item(item_id: int):
    result = collection.delete_one({"_id": item_id})
    if result.deleted_count == 1:
        return {"message": "Item deleted successfully"}
    else:
        raise HTTPException(status_code=404, detail="Item not found")
