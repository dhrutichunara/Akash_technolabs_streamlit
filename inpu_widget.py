#Input widgets
import streamlit as st
import time



st.number_input('Pick a number',0,10)
st.text_input('Email addresss')
st.date_input('Date of Birth')
st.time_input('School time')
st.text_area('Description')
st.file_uploader('Upload a photo')
st.color_picker('Choose your fav color')