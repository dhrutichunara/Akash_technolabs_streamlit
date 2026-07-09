
import streamlit as st
import time




#Selection Box

hobby = st.selectbox("Hobbies",['Singing','Dancing','Reading','sports'])

st.write("Your hobby is:",hobby)

#Multi - Selectbox


hobby = st.multiselect("Hobbies",['Singing','Dancing','Reading','sports'])

st.write("You selected",len(hobby), 'hobby')
