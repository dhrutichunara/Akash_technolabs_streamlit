
import streamlit as st
import time



#Odd-even 


no1 = st.text_input("Enter No")


if(st.button("PinchMe")):
    if int(no1) % 2 == 0:
        st.title("No is Even")
    else :
        st.title("No is Odd")