import streamlit as st


st.title("Ops Console")
st.write("This app monitors real repository data.")

st.title("Widgets - text_input")
name = st.text_input("your name:")

if st.button("scan now"):
    st.write("scanning...")

    st.slider("slider",10,65,10,67)

if "count" not in st.session_state:
    st.session_state.count = 0


if st.button("Add one"):
    st.session_state.count += 1
st.write(st.session_state.count)
st.write("Total:", st.session_state.count)

if st.button("Add 5 point"):
    st.session_state.count += 5

if st.button("Reset"):
    st.session_state.count = 0

st.write("Total:", st.session_state.count)

agree=st.checkbox("Agree to T&Cs")

if agree:
    st.write("You agreed to T&Cs")
else:
    st.write("You did not agree to T&Cs")