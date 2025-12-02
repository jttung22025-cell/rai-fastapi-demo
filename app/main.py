from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="No-Brainer Backend Demo")

class Item(BaseModel):
    name: str
    value: float

class BMIInput(BaseModel):
    height_cm: float
    weight_kg: float

@app.get("/")
def read_root():
    return {"message": "Hello from your FastAPI app on Render!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/echo")
def echo_item(item: Item):
    return {"received": item}

@app.post("/bmi")
def calculate_bmi(data: BMIInput):
    height_m = data.height_cm / 100
    bmi = data.weight_kg / (height_m ** 2)
    return {
        "height_cm": data.height_cm,
        "weight_kg": data.weight_kg,
        "bmi": round(bmi, 2)
    }
