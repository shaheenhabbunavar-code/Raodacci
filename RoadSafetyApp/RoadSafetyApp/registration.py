import streamlit as st
import mysql.connector
import bcrypt


def register():

    st.subheader("Create New Account")

    with st.form("register_form"):

        name = st.text_input("Full Name")
        email = st.text_input("Email")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        confirm = st.text_input("Confirm Password", type="password")

        submit = st.form_submit_button("Register")

        if submit:

            if not all([name.strip(), email.strip(),
                        username.strip(), password, confirm]):
                st.error("Please fill all fields")

            elif password != confirm:
                st.error("Passwords do not match")

            elif len(password) < 8:
                st.error("Password must contain at least 8 characters")

            elif len(password.encode()) > 72:
                st.error("Password is too long")

            else:

                hashed = bcrypt.hashpw(
                    password.encode(),
                    bcrypt.gensalt()
                ).decode()

                conn = None
                cursor = None

                try:
                    conn = mysql.connector.connect(
                        **dict(st.secrets["mysql"])
                    )

                    cursor = conn.cursor()

                    query = """
                    INSERT INTO users
                    (full_name, email, username, password_hash)
                    VALUES (%s, %s, %s, %s)
                    """

                    cursor.execute(
                        query,
                        (name.strip(), email.strip(),
                         username.strip(), hashed)
                    )

                    conn.commit()

                    st.success("Registration successful!")

                except mysql.connector.IntegrityError:
                    st.error("Username or email already exists")

                except mysql.connector.Error:
                    st.error("Database connection or registration failed")

                finally:
                    if cursor is not None:
                        cursor.close()

                    if conn is not None:
                        conn.close()
                        