
import streamlit as st
import requests

# Page Config
st.set_page_config(
    page_title="Titanic Predictor",
    layout="centered"
)

# Title
st.title("🚢 Titanic Survival Prediction")

st.write("Enter Passenger Details")

# Inputs
pclass = st.selectbox(
    "Passenger Class",
    [1, 2, 3]
)

sex = st.selectbox(
    "Gender",
    ["male", "female"]
)

age = st.number_input(
    "Age",
    min_value=1.0,
    max_value=100.0,
    value=22.0
)

fare = st.number_input(
    "Fare",
    min_value=0.0,
    value=7.25
)

# Predict Button
if st.button("Predict"):

    # Backend URL
    url = "http://127.0.0.1:8000/predict"

    # Data
    data = {
        "pclass": pclass,
        "sex": sex,
        "age": age,
        "fare": fare
    }

    try:

        # Send Request
        response = requests.post(url, json=data)

        # Convert Response
        result = response.json()

        # Error Handling
        if "error" in result:

            st.error(result["error"])

        else:

            prediction_score = result["prediction_score"]
            final_result = result["result"]

            st.success(f"Prediction Score: {prediction_score:.4f}")

            if final_result == "Survived":

                st.balloons()
                st.success("Passenger Survived")

            else:

                st.error("Passenger Did Not Survive")

    except Exception as e:

        st.error(f"Connection Error: {e}")

