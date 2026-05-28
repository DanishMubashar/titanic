from fastapi import FastAPI
from pydantic import BaseModel

import pandas as pd
import joblib

# Load Model
model = joblib.load("titanic_pipeline_model.pkl")

# Create App
app = FastAPI()

# Input Schema
class PassengerData(BaseModel):

    pclass: int
    sex: str
    age: float
    fare: float


# Home Route
@app.get("/")
def home():

    return {
        "message": "Titanic Survival Prediction API Running"
    }


# Prediction Route
@app.post("/predict")
def predict(data: PassengerData):

    try:

        # Convert Input into DataFrame
        input_data = pd.DataFrame({
            "pclass": [data.pclass],
            "sex": [data.sex],
            "age": [data.age],
            "fare": [data.fare]
        })

        # Prediction
        prediction = model.predict(input_data)

        # Convert numpy value to float
        prediction = float(prediction[0])

        # Final Result
        if prediction >= 0.5:
            result = "Survived"
        else:
            result = "Did Not Survive"

        return {
            "prediction_score": prediction,
            "result": result
        }

    except Exception as e:

        return {
            "error": str(e)
        }
