# python streamlit_basics.py
# streamlit run test/streamlit_basics.py

import streamlit as st

# basics element
st.title("Streamlit Intro")
st.write("This is where we will learn streamlit")

# Getting user input 
name = st.text_input("What is your name?")
if name:
    st.write(f"Welcome, {name}! Ready to build something amazing?")
    
# More interactive elements
age = st.slider("Your age", 0, 100)
gender = st.radio("Gender", ("Male", "Female", "Other"))
interest = st.selectbox("Interested in", ("CV", "ML", "BOTH"))

if st.button("Create profile"):
    st.write(f"Age: {age}, Gender : {gender}, Interest : {interest}")
    
# Stream session_state
# session_state is like a dictionary

if "profiles" not in st.session_state:
    st.session_state.profiles = []
    
new_profile = {"Name" : name,
               "Age" : age,
               "Gender" : gender,
               "Interest": interest}

if st.button("Save and Show profile"):
    st.session_state.profiles.append(new_profile)
    st.write(f"All profiles : ", st.session_state.profiles)
    
