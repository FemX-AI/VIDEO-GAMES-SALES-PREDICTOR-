from pydantic import BaseModel
from fastapi import FastAPI
import joblib 
import pandas as pd
from model_util import obj, prep

# Initialize the FastAPI app.
app = FastAPI()

class InputData(BaseModel):
    # Initialize the fields/columns with their types.
    name :str
    platform :str
    year :int
    genre :str
    publisher :str 
    na_sales :float
    eu_sales :float
    jp_sales :float
    other_sales :float
    average_total_sales :float

@app.post("/predict")
async def predict(data: InputData):
    # Convert the input data to a dictionary and then to a DataFrame
    input_dict = data.dict()
    input_df = pd.DataFrame([input_dict])
    input_df_prep= prep.transform(input_df)
    
    # Make a prediction using the loaded model
    prediction = obj.predict(input_df_prep)
    
    return {"predicted_global_sales": prediction[0]}
