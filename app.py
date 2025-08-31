import streamlit as st
import pandas as pd
import pickle


with open("flight_price_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("training_columns.pkl", "rb") as f:
    training_columns = pickle.load(f)

st.title("✈️ Flight Price Prediction App")
st.write("Enter flight details to predict the ticket price.")


airline = st.selectbox("Airline", ["IndiGo", "Air India", "Jet Airways", "SpiceJet", "Vistara", "GO_FIRST", "AirAsia"])
source_city = st.selectbox("Source City", ["Delhi", "Kolkata", "Mumbai", "Chennai", "Bangalore", "Hyderabad"])
departure_time = st.selectbox("Departure Time", ["Morning", "Afternoon", "Evening", "Night", "Late Night", "Early Morning"])
stops = st.selectbox("Total Stops", ["non-stop", "1 stop", "2 stops", "3 stops", "4 stops"])
arrival_time = st.selectbox("Arrival Time", ["Morning", "Afternoon", "Evening", "Night", "Late Night", "Early Morning"])
destination_city = st.selectbox("Destination City", ["Delhi", "Kolkata", "Mumbai", "Chennai", "Bangalore", "Hyderabad"])
travel_class = st.selectbox("Class", ["Economy", "Business"])
duration = st.number_input("Duration (in hours)", min_value=0.0, max_value=50.0, step=0.5)
days_left = st.number_input("Days Left Before Journey", min_value=0, max_value=365, step=1)

input_data = {
    "airline": airline,
    "source_city": source_city,
    "departure_time": departure_time,
    "stops": stops,
    "arrival_time": arrival_time,
    "destination_city": destination_city,
    "class": travel_class,
    "duration": duration,
    "days_left": days_left
}


input_df = pd.DataFrame([input_data])


input_encoded = pd.get_dummies(input_df)


input_encoded = input_encoded.reindex(columns=training_columns, fill_value=0)


if st.button("Predict Price"):
    prediction = model.predict(input_encoded)[0]
    st.success(f"💰 Predicted Flight Price: ₹ {round(prediction, 2)}")
