import streamlit as st

st.set_page_config(page_title="Crypto Volatility & Risk Analyzer")

# ---- SESSION STATE ----
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---- LOGIN PAGE ----
def login_page():
    st.title("🔐 Login Page - Crypto Volatility & Risk Analyzer")

    name = "admin"
    passwd = "1234"

    user_name = st.text_input("Username", placeholder="name")
    user_password = st.text_input("Password", placeholder="password", type="password")

    if st.button("Login"):
        if name == user_name and passwd == user_password:
            st.session_state.logged_in = True
            st.success("Successfully logged in")
            st.rerun()
        else:
            st.error("Wrong username or password")

# ---- ROUTING ----
if st.session_state.logged_in:
    import dashboard
    dashboard.show_dashboard()
else:
    login_page()
