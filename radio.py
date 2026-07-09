#Radio Button
import streamlit as st
import time


status = st.radio("Select Gender:",('Male','Female'))

if (status == 'Male'):
    st.success("Male")
else :
    st.success("Female")
