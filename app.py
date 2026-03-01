import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model/py --versionmodel.pkl", "rb"))
import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("🏠 House Price Prediction App")

st.write("Enter the house details below")

# Input fields
area = st.number_input("Area (sqft)")
bedrooms = st.number_input("Bedrooms")
bathrooms = st.number_input("Bathrooms")
stories = st.number_input("Stories")
parking = st.number_input("Parking")

# Prediction button
if st.button("Predict Price"):
    
    features = np.array([[area, bedrooms, bathrooms, stories, parking]])
    
    prediction = model.predict(features)
    
    st.success(f"Estimated House Price: {prediction[0]}")