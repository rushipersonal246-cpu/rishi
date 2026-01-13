import streamlit as st
st.title("make a simple calculate app")
num1  = st.number_input("enter the first numnber")
num2 =st.number_input("enter the second number")
operation = st.selectbox("select operation",["add","sub"])
if st.button("calculate"):
    if operation == "add":
        result=num1+num2
    elif operation =="sub":
        result=num1-num2
    else:
        st.write("select a valid input")
    st.write("the result:",result)