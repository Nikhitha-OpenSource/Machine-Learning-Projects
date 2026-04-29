import os
import logging
import json
import numpy
import joblib

def init():
    """
    This function is called when the container is initialized/started, typically after create/update of the deployment.
    You can write the logic here to perform init operations like caching the model in memory.
    """
    global model
    # AZUREML_MODEL_DIR is an environment variable created during deployment.
    # It is the path to the model folder (./azureml-models/$MODEL_NAME/$VERSION)
    model_path = os.path.join(
        os.getenv("AZUREML_MODEL_DIR"), "fuel_efficiency_model.pkl"
    )
    # Deserialize the model file back into a scikit-learn model
    model = joblib.load(model_path)
    logging.info("Init complete. Vehicle model loaded.")

def run(raw_data):
    """
    This function is called for every invocation of the endpoint to perform the actual scoring/prediction.
    """
    logging.info("Request received")
    try:
        # 1. Parse the incoming JSON data
        data = json.loads(raw_data)["data"]
        # 2. Convert to numpy array
        data = numpy.array(data)
        # 3. Predict the MPG
        result = model.predict(data)
        logging.info("Request processed")
        # 4. Return the result as a JSON string
        return result.tolist()
    except Exception as e:
        error_msg = str(e)
        logging.error(error_msg)
        return {"error": error_msg}
