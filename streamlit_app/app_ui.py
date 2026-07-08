import streamlit as st 
import requests

st.title('VIDEO_GAME_SALES_APP')


Name = st.text_input("Game Name")

Platform = st.text_input("Game platform")

Year = st.number_input("Release Year", min_value=1970, max_value=2024, step=1)

All_genre = ['sports' , 'platform' , 'racing' , 'role_playing' , 'puzzle', 'misc' ,
              'shooter' , 'simulation' , 'action' , 
              'fighting' , 'adventure' , 'strategy']

Genre = st.selectbox('Game genre', All_genre)

Publisher = st.text_input('Game publisher')

Na_sales = st.number_input('Na_sales')

Jp_sales = st.number_input('Jp_sales')

Eu_sales = st.number_input('Eu_sales')

Other_sales = st.number_input('Other_sales')

Average_sales = st.number_input('Average_sales')

payload = {
    "name": Name,
    "platform": Platform,
    "year": int(Year),
    "genre": Genre,
    "publisher": Publisher,
    "na_sales": float(Na_sales),
    "eu_sales": float(Eu_sales),
    "jp_sales": float(Jp_sales),
    "other_sales": float(Other_sales),
    "average_total_sales": float(Average_sales)
}

if st.button('Predicted_global_sale'):
    
    try : 
        reponse = requests.post("http://127.0.0.1:8000/predict", json=payload)

        if reponse.status_code == 200:
            result = reponse.json()
            print("Prediction successful!")
            st.write("Predicted Global Sales: ", result["predicted_global_sales"])

        else :
            print("Prediction failed with status code:", reponse.status_code)

    except Exception as e:
        print("An error occurred: Server not found. Please ensure the FastAPI server is running.")

