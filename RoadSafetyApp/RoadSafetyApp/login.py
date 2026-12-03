import streamlit as st
import hmac
import mysql.connector
import bcrypt
from registration import register


# Verify username and password

def verify_user(username, password):

    # Existing admin login

    if (
        hmac.compare_digest(
            username.encode(),
            st.secrets["login"]["username"].encode()
        )
        and hmac.compare_digest(
            password.encode(),
            st.secrets["login"]["password"].encode()
        )
    ):
        return True

    # Registered user login

    conn = None
    cursor = None

    try:

        conn = mysql.connector.connect(
            **dict(st.secrets["mysql"])
        )

        cursor = conn.cursor()

        cursor.execute(
            "SELECT password_hash FROM users WHERE username = %s",
            (username,)
        )

        result = cursor.fetchone()

        if result and len(password.encode()) <= 72:

            return bcrypt.checkpw(
                password.encode(),
                result[0].encode()
            )

        return False

    except mysql.connector.Error:

        st.error("Database connection failed")
        return False

    finally:

        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


# Login and Registration

def login():

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in:
        return True

    st.title("🔐 Smart City Road Safety")

    st.caption(
        "Welcome! Login or Register to access your dashboard."
    )

    choice = st.radio(
        "Select Option",
        ["Login", "Register"],
        horizontal=True
    )

    left, center, right = st.columns([1, 2, 1])

    with center:

        if choice == "Register":

            register()
            return False

        with st.form("login_form"):

            st.subheader("User Login")

            username = st.text_input("Username")

            password = st.text_input(
                "Password",
                type="password"
            )

            submit = st.form_submit_button(
                "Login",
                use_container_width=True
            )

            if submit:

                if verify_user(username.strip(), password):

                    st.session_state.logged_in = True

                    st.session_state.username = username.strip()

                    st.rerun()

                else:

                    st.error("Invalid username or password")

    return False


# Logout

def logout():

    st.markdown("""
    <style>

    [data-testid="stSidebar"] [data-testid="stAlert"] p {
        color: black !important;
    }

    [data-testid="stSidebar"] button p {
        color: black !important;
    }

    </style>
    """, unsafe_allow_html=True)

    st.sidebar.divider()

    username = st.session_state.get("username", "Admin")

    st.sidebar.success(f"Welcome, {username}")

    if st.sidebar.button(
        "🚪 Logout",
        use_container_width=True
    ):

        st.session_state.clear()

        st.rerun()