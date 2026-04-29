import urllib.request
import json

# 1. Define your test data correctly as a dictionary
data = {
    "data": [
        [2500, 3, 10, 8]  # Sqft, Bedrooms, Age, etc.
    ]
}

body = str.encode(json.dumps(data))

url = 'https://student-housing-api-75282.centralindia.inference.ml.azure.com/score'
api_key = 'CX5tgd6h7rwJeflvMMNDjc9IhS6cFy8JSFpvyBb8xKumx2gBwaUXJQQJ99CBAAAAAAAAAAAAINFRAZML4T0V'

if not api_key:
    raise Exception("A key should be provided to invoke the endpoint")

# 2. ADDED THE DEPLOYMENT HEADER HERE
headers = {
    'Content-Type': 'application/json', 
    'Accept': 'application/json', 
    'Authorization': ('Bearer ' + api_key),
    'azureml-model-deployment': 'housepricemodel-12'  # <--- Crucial fix
}

req = urllib.request.Request(url, body, headers)

try:
    response = urllib.request.urlopen(req)
    result = response.read()
    # Decode the bytes to a readable string/JSON
    print("✅ Prediction Result:")
    print(result.decode('utf-8'))

except urllib.error.HTTPError as error:
    print("❌ The request failed with status code: " + str(error.code))
    print(error.info())
    print(error.read().decode("utf8", 'ignore'))
except Exception as e:
    print(f"❌ An error occurred: {e}")