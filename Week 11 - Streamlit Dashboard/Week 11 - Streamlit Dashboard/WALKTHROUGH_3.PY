import streamlit as st
import bcrypt


def require_login():
    if not st.session_state.get("logged_in", False):
        st.warning("Please log in first.")
        st.stop()


def register_user(username, password):
    if not username or not password:
        return False, "Fill in both fields"
    if username in st.session_state.users:
        return False, "Username already taken"
    st.session_state.users[username] = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return True, f"Registered {username}. Now log in below."


def login_user(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None or not bcrypt.checkpw(password.encode(), hashed):
        return False, "Wrong username or password"
    return True, "Logged in"


if "users" not in st.session_state:
    st.session_state.users = {}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_user" not in st.session_state:
    st.session_state.current_user = None

if st.session_state.logged_in:
    st.title("Protected Dashboard")
    st.success(f"Welcome, {st.session_state.current_user}! This is the protected message.")
    if st.button("Log out"):
        st.session_state.logged_in = False
        st.session_state.current_user = None
        st.rerun()
    st.stop()

st.header("Contact form")
with st.form("contact_form"):
    name = st.text_input("Name", key="contact_name")
    city = st.text_input("City", key="contact_city")
    contact_submitted = st.form_submit_button("Submit")

if contact_submitted:
    st.success(f"Thanks {name} from {city}!")

st.header("Register")
with st.form("register_form"):
    new_user = st.text_input("Username", key="reg_user")
    new_pass = st.text_input("Password", type="password", key="reg_pass")
    register = st.form_submit_button("Register")

if register:
    ok, message = register_user(new_user, new_pass)
    if ok:
        st.success(message)
    else:
        st.error(message)

st.header("Login")
with st.form("login_form"):
    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")
    login_submitted = st.form_submit_button("Log in")

if login_submitted:
    ok, message = login_user(username, password)
    if ok:
        st.session_state.logged_in = True
        st.session_state.current_user = username
        st.rerun()
    else:
        st.error(message)