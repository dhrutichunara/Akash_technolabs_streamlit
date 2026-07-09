import streamlit as st

st.title("GST Calculator")

choice = st.radio("Select Type", ["Exclusive GST", "Inclusive GST"])

rate = st.selectbox("Select GST Rate", [5, 12, 18, 28])

amount = st.number_input("Enter Amount", min_value=0.0)

if st.button("Calculate"):

    if choice == "Exclusive GST":

        gst = (amount * rate) / 100
        total = amount + gst

        st.write("Amount =", amount)
        st.write("GST =", gst)
        st.write("Total Amount =", total)

    else:

        gst = (amount * rate) / (100 + rate)
        original = amount - gst

        st.write("Original Amount =", original)
        st.write("GST =", gst)
        st.write("Total Amount =", amount)