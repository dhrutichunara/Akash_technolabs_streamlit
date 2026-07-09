import streamlit as st

st.title('Sum of Numbers')

n1 = st.number_input("Enter n1")
n2 = st.number_input("Enter n2")
ans = n1 + n1

if(st.button('Calculate Sum')):
    st.text("Sum is {}" .format(ans))