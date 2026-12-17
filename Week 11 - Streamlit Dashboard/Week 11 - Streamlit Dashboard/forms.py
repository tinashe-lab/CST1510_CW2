
import streamlit as st
import bcrypt

st.title("User Registration")

# Store users
if "users" not in st.session_state:
    st.session_state.users = {}

users = st.session_state.users

# Registration form
with st.form("register form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Register")

if submitted:
    if username and password:
        hashed = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )

        users[username] = hashed
        st.success(f"Registered {username}!")
    else:
        st.error("Please enter a username and password.")


# Login function
def login(username, password, users):
    hashed = users.get(username)

    if hashed is None:
        return False

    return bcrypt.checkpw(password.encode(), hashed)


# Login state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Login form
with st.form("login form"):
    login_username = st.text_input("Login username")
    login_password = st.text_input("Login password", type="password")
    login_submitted = st.form_submit_button("Login")

if login_submitted:
    if login(login_username, login_password, users):
        st.session_state.logged_in = True
        st.success("Login successful!")
        st.rerun()
    else:
        st.error("Incorrect username or password.")


# Protected dashboard
if st.session_state.logged_in:
    st.title("Protected Dashboard")
    st.success("You are logged in!")
