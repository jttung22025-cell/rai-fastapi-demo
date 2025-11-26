from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="No-Brainer Backend Demo")

class Item(BaseModel):
    name: str
    value: float

@app.get("/")
def read_root():
    return {"message": "Hello from your FastAPI app on Render!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/echo")
def echo_item(item: Item):
    return {"received": item}

