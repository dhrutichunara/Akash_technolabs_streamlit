import streamlit as st
from PIL import Image
import time

#Display Image
img = Image.open("LML.jpg")

st.image(img,width=200)

