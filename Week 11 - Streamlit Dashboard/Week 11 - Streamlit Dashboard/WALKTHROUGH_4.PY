
import streamlit as st
import bcrypt


@st.cache_data
def get_app_info():
    return "Welcome to the user management system."


if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = None


st.sidebar.title("User Management")

page = st.sidebar.selectbox(
    "Choose a page",
    ["Contact Form", "Register", "Login"]
)


if page == "Contact Form":
    st.header("Contact Form")

    with st.form("contact_form"):
        name = st.text_input("Name")
        city = st.text_input("City")
        submitted = st.form_submit_button("Submit")

    if submitted:
        st.success(f"Thanks {name} from {city}!")


elif page in ["Register", "Login"]:

    col1, col2 = st.columns(2)

    with col1:
        st.header("Register")

        with st.form("register_form"):
            new_user = st.text_input("Username", key="reg_user")
            new_pass = st.text_input("Password", type="password", key="reg_pass")
            register = st.form_submit_button("Register")

        if register:
            if not new_user or not new_pass:
                st.error("Fill in both fields")
            elif new_user in st.session_state.users:
                st.error("Username already taken")
            else:
                st.session_state.users[new_user] = bcrypt.hashpw(
                    new_pass.encode(), bcrypt.gensalt()
                )
                st.success("Registration successful!")

    with col2:
        st.header("Login")

        with st.form("login_form"):
            username = st.text_input("Username", key="login_user")
            password = st.text_input("Password", type="password", key="login_pass")
            login = st.form_submit_button("Log in")

        if login:
            hashed = st.session_state.users.get(username)

            if hashed and bcrypt.checkpw(password.encode(), hashed):
                st.session_state.logged_in = True
                st.session_state.current_user = username
                st.success("Logged in successfully!")
            else:
                st.error("Wrong username or password")


if st.session_state.logged_in:
    st.title("Protected Dashboard")
    st.success(f"Welcome, {st.session_state.current_user}!")
    st.write(get_app_info())

    if st.button("Log out"):
        st.session_state.logged_in = False
        st.session_state.current_user = None
        st.rerun()
