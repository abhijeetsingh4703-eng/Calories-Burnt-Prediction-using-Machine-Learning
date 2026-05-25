from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load the trained model and scaler
model = joblib.load('xgboost_model.pkl')
scaler = joblib.load('scaler.pkl')

app = FastAPI(title="Calories Burnt Prediction API")

class UserData(BaseModel):
    Gender: int # 0 for male, 1 for female
    Age: int
    Height: float
    Weight: float
    Duration: float
    Heart_Rate: float

@app.post("/predict")
def predict_calories(data: UserData):
    # Prepare the input array in the correct order: Gender, Age, Height, Weight, Duration, Heart_Rate
    input_features = np.array([[data.Gender, data.Age, data.Height, data.Weight, data.Duration, data.Heart_Rate]])
    
    # Scale the features
    scaled_features = scaler.transform(input_features)
    
    # Predict
    prediction = model.predict(scaled_features)
    
    return {"estimated_calories_burnt": float(prediction[0])}
