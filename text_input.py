#Text Input
import streamlit as st
import time




name = st.text_input("Enter Your name","Type Here...")

if(st.button('Submit')):
    result = name.title()
    st.success(result)



namee = st.text_input("Enter Name")
print(namee)

if(st.button("ClickMe")):
    st.title(namee)