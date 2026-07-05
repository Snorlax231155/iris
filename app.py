import os
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI(
    title="Iris Species Classifier",
    description="API for classifying Iris species (Setosa, Versicolor, Virginica) using morphological dimensions",
    version="1.0.0"
)

# Load model metadata
model_path = os.path.join(os.path.dirname(__file__), "iris_model.joblib")
model_data = None
if os.path.exists(model_path):
    try:
        model_data = joblib.load(model_path)
    except Exception as e:
        print(f"Error loading model: {e}")

class IrisFeatures(BaseModel):
    sepal_length: float = Field(..., example=5.1, ge=0.1, le=15.0)
    sepal_width: float = Field(..., example=3.5, ge=0.1, le=15.0)
    petal_length: float = Field(..., example=1.4, ge=0.1, le=15.0)
    petal_width: float = Field(..., example=0.2, ge=0.1, le=15.0)

@app.get("/")
def read_root():
    static_index = os.path.join(os.path.dirname(__file__), "static", "index.html")
    if os.path.exists(static_index):
        return FileResponse(static_index)
    return {"message": "Iris Species Classifier API is running. GUI files are missing."}

@app.post("/predict")
def predict_species(features: IrisFeatures):
    global model_data
    if model_data is None:
        if os.path.exists(model_path):
            try:
                model_data = joblib.load(model_path)
            except Exception as e:
                raise HTTPException(status_code=500, detail=f"Model exists but could not be loaded: {str(e)}")
        else:
            raise HTTPException(status_code=500, detail="Model file (iris_model.joblib) not found. Please train the model first.")
            
    # Create DataFrame for prediction
    data = pd.DataFrame([{
        'sepal_length': features.sepal_length,
        'sepal_width': features.sepal_width,
        'petal_length': features.petal_length,
        'petal_width': features.petal_width
    }])
    
    try:
        model = model_data['model']
        target_names = model_data['target_names']
        
        # Predict species and probabilities
        pred_idx = model.predict(data)[0]
        predicted_species = target_names[pred_idx]
        
        probabilities = model.predict_proba(data)[0]
        prob_dict = {target_names[i]: float(probabilities[i]) for i in range(len(target_names))}
        
        return {
            "species": predicted_species.capitalize(),
            "probabilities": prob_dict
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction error: {str(e)}")

# Mount static folder
static_path = os.path.join(os.path.dirname(__file__), "static")
if not os.path.exists(static_path):
    os.makedirs(static_path)

app.mount("/static", StaticFiles(directory=static_path), name="static")
