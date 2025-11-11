import streamlit as st 
st.title("1. Hello Streamlit!")
st.header("Welcome to my first streamlit app!!!")

name = st.text_input("Enter your name")
age = st.number_input("Enter your age:",1,100)

if st.button("Submit"):
    st.success(f"Hey {name} ! You are {age} years old !")