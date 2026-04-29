import urllib.request
import json
import ssl

# 1. Define your test vehicle data
# Features must match training: ['Engine Size', 'Horsepower', 'Weight', 'Cylinders', 'Model Year']
data = {
    "data": [
        [200, 150, 3200, 6, 2018],  # Vehicle 1: A mid-size V6 car from 2018
        [120, 90, 2200, 4, 2022]    # Vehicle 2: A small, light 4-cylinder car from 2022
    ]
}

body = str.encode(json.dumps(data))

# 2. Paste your endpoint details here
url = 'https://nikhi-ljdxx.centralindia.inference.ml.azure.com/score'
api_key = 'FbkBcKoDhvcRXtqkTzliCpdvJwTvQUiSzf4uhVkFKukBlPDDN86dJQQJ99CBAAAAAAAAAAAAINFRAZML1VJB'


if not api_key:
    raise Exception("A key should be provided to invoke the endpoint")

# 3. Set the headers (Including the specific deployment name!)
headers = {
    'Content-Type': 'application/json', 
    'Accept': 'application/json', 
    'Authorization': ('Bearer ' + api_key),
    'azureml-model-deployment': 'vehicle-mpg-model-1'  # <--- Tells Azure exactly which container to use
}

# Ignore SSL warnings if you are testing locally
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

req = urllib.request.Request(url, body, headers)

try:
    print("Sending vehicle data to Azure ML Endpoint...")
    response = urllib.request.urlopen(req, context=ctx)
    result = response.read()
    
    print("\n✅ Prediction Result (Miles Per Gallon):")
    print(result.decode('utf-8'))

except urllib.error.HTTPError as error:
    print("\n❌ The request failed with status code: " + str(error.code))
    print(error.info())
    print(error.read().decode("utf8", 'ignore'))
except Exception as e:
    print(f"\n❌ An error occurred: {e}")
