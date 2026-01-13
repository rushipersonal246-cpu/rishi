import streamlit as st

st.title("some basic command like slider button etc")
age = st.slider("enter your age",1,100)
city =st.selectbox("choose your city",["delhi","mumbai","pune","kolkata"])
if st.button("show detail"):
    st.write("age",age)
    st.write("city",city)

