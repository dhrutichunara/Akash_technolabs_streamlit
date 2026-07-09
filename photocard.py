import streamlit as st

st.title("Image Gallery")

image_list = [
    "image1.jpg",
    "image1.jpg",
    "image1.jpg",
    "image1.jpg",
    "image1.jpg",
    "image1.jpg"
]

name_list = [
    "Image 1",
    "Image 2",
    "Image 3",
    "Image 4",
    "Image 5",
    "Image 6"
]

# First Row
col1, col2, col3 = st.columns(3)

with col1:
    st.image(image_list[0], width=200)
    st.write(name_list[0])

with col2:
    st.image(image_list[1], width=200)
    st.write(name_list[1])

with col3:
    st.image(image_list[2], width=200)
    st.write(name_list[2])

# Second Row
col4, col5, col6 = st.columns(3)

with col4:
    st.image(image_list[3], width=200)
    st.write(name_list[3])

with col5:
    st.image(image_list[4], width=200)
    st.write(name_list[4])

with col6:
    st.image(image_list[5], width=200)
    st.write(name_list[5])