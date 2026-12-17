import streamlit as st


st.title("First Streamlit App")
st.write("IDK STREAMLIT")

st.write("This line...")
st.write("...comes after the one above, exactly like the code.")

st.write("my slider")
st.slider("slider",10,65,10,67)

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1
st.write(st.session_state.count)
st.write("Total:", st.session_state.count)

if st.button("minus 5 point"):
    st.session_state.count -= 5

if st.button("Reset"):
    st.session_state.count = 0

st.write("Total:", st.session_state.count)
