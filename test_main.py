import requests

payload = {
    
"name": "wii_sport" , 
"platform" :"wii" ,
"year" : 2006 ,
"genre" : "sports" ,
"publisher" : "nintendo" ,
"na_sales" : 41.49 , 
"eu_sales" : 29.02 ,
"jp_sales" : 3.77 ,
"other_sales" : 8.46,
"average_total_sales" : 20.67}

# To get predictions from the api 
def test_predict():
    try : 
        reponse = requests.post("http://127.0.0.1:8000/predict", json=payload)

        if reponse.status_code == 200:
            result = reponse.json()
            print("Prediction successful!")
            print("Predicted Global Sales: ", result["predicted_global_sales"])

        else :
            print("Prediction failed with status code:", reponse.status_code)

    except Exception as e:
        print("An error occurred: Server not found. Please ensure the FastAPI server is running.")

if __name__ == "__main__":
    test_predict()