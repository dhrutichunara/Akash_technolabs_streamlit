#Mini Calculator

import streamlit as st
import time

st.title('Mini Calculator')

number1 = st.number_input("Enter no 1")
number2 = st.number_input("Enter no 2")

col1,col2,col3,col4 = st.columns(4)

with col1:
    Sum = st.button('Sum')


with col2:
    Sub = st.button('Sub')

with col3:
    Mul = st.button('Mul')

with col4:
    Div = st.button('Div')


if Sum:
    ans = number1 + number2
    st.text("Sum is {}.".format(ans))


if Sub:
    ans = number1 - number2
    st.text("Sub is {}.".format(ans))



if Mul:
    ans = number1 * number2
    st.text("Multiplication is {}.".format(ans))


if Div:
    ans = number1 / number2
    st.text("Division is {}.".format(ans))



