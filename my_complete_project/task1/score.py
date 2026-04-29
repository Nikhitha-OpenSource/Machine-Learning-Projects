import os
import json
import joblib
import pandas as pd

def init():
    """This function runs once when the endpoint starts."""
    global model
    # AZUREML_MODEL_DIR is a built-in variable pointing to where your model was saved
    model_path = os.path.join(os.getenv('AZUREML_MODEL_DIR'), 'house_price_model.pkl')
    model = joblib.load(model_path)

def run(raw_data):
    """This function runs every time someone sends data to the endpoint."""
    try:
        # Parse the incoming JSON data
        data = json.loads(raw_data)['data']
        # Convert it to a Pandas DataFrame using your exact column names
        df = pd.DataFrame(data, columns=['Size_sqft', 'Bedrooms', 'Age_years', 'Location_Score'])
        # Predict the price
        predictions = model.predict(df)
        # Return the predicted price as a JSON list
        return predictions.tolist()
    except Exception as e:
        return {"error": str(e)}