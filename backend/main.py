# backend/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from fastapi.middleware.cors import CORSMiddleware
import joblib

from config import MODEL_PATH, TOKENIZER_PATH, MAX_SEQUENCE_LENGTH
from utils import clean_text

app = FastAPI(title="Phishing Email Detection API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

try:
    model = load_model(MODEL_PATH)
    tokenizer = joblib.load(TOKENIZER_PATH)
    print("Assets loaded successfully! Server is ready.")
except Exception as e:
    print(f"Error loading assets: {e}")

class EmailRequest(BaseModel):
    text: str

@app.post("/predict")
async def predict_phishing(request: EmailRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Email text cannot be empty.")
    
    cleaned_text = clean_text(request.text)
    sequence = tokenizer.texts_to_sequences([cleaned_text])
    padded_sequence = pad_sequences(sequence, maxlen=MAX_SEQUENCE_LENGTH, padding='post', truncating='post')
    
    prediction = model.predict(padded_sequence)
    confidence = float(prediction[0][0])
    is_phishing = confidence > 0.5
    
    return {
        "is_phishing": is_phishing,
        "confidence_score": round(confidence, 4), 
        "status": "Phishing" if is_phishing else "Safe"
    }