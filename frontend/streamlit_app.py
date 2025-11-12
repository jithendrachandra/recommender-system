# Simple UI (or React/Vue if advanced)
import streamlit as st
import requests

st.title("Movie Recommender System")
user_id = st.number_input("Enter User ID:", min_value=1, value=1)
n = st.slider("Number of recommendations:", 1, 20, 5)

if st.button("Get Recommendations"):
    url = f"http://localhost:8000/recommend?user_id={user_id}&n={n}"
    response = requests.get(url)
    if response.status_code == 200:
        st.write("Recommended Movie IDs:", response.json()["recommendations"])
    else:
        st.write("Error:", response.text)
