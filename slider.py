#Slider
import streamlit as st
import time



level = st.slider("Select the level",1,5)

st.text('Selected: {}' .format(level))