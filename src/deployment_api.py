from fastapi import FastAPI
import joblib

app = FastAPI()
model = joblib.load("model.pkl")

@app.post("/predict")
def predict(input_data: dict):
    # convert input to vector here
    prediction = model.predict([list(input_data.values())])
    return {"readmission_risk": int(prediction[0])}
