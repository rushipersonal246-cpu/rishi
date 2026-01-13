import streamlit as st
import google.generativeai as genai


st.title("welcome to my streamlit app")
user_input = st.text_input("ask me any think")
genai.configure(api_key="AIzaSyAiWIxAQr0PfKg15OA0h_uNwi6t32GdP08")

model = genai.GenerativeModel("models/gemini-2,5-flash")
if user_input:
    response=model.generate_content(user_input)
    st.write("response:",response.text)