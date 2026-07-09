#Mini Calculator using Radio Button

import streamlit as st
import time


st.title('Mini Calculator')

numberr1 = st.number_input("Enter number 1")
numberr2 = st.number_input("Enter number 2")

action = st.radio('Select your action:',('Summ','Subb','Mull','Divv'),horizontal=True)


if (action == 'Summ'):
    anss = numberr1 + numberr2
    st.success("Sum is {}.".format(anss))


if (action == 'Subb'):
    anss = numberr1 - numberr2
    st.success("Sub is {}.".format(anss))



if (action == 'Mull'):
    anss = numberr1 * numberr2
    st.success("Multiplication is {}.".format(anss))


if (action == 'Divv'):
    anss = numberr1 / numberr2
    st.success("Division is {}.".format(anss))
