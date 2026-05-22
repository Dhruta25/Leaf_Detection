from fastapi import FastAPI,HTTPException,UploadFile, File
from PIL import Image

from app.schema import tomato
from app.predict import predict_disease
import io

app = FastAPI()

@app.get("/")
async def home():
    return {
        "message" : "Tomato Disease Detection API"
    }

@app.post("/predict/")
async def predict(file : UploadFile = File(...)):
    content = await file.read()
    image = Image.open(io.BytesIO(content)).convert("RGB")
    prediction_class,confidence = predict_disease(image)
    return {
        "filename" : file.filename,
        "prediction" : prediction_class,
        "confidence_score" : confidence
    }