import streamlit as st
from core.portfolio_style import (
    apply_portfolio_style,
    render_page_header
)


from core.navigation import render_sidebar

from core.auth import (
    register_user,
    login_user,
    get_current_user,
    get_profile,
    save_profile,
    logout_user
)


st.set_page_config(
    page_title="My Account | AI Job Radar",
    page_icon="👤",
    layout="wide"
)

render_sidebar()

apply_portfolio_style()


# ---------------------------------
# Page header
# ---------------------------------

st.html('\n<div style="\n    background: #102B50;\n    color: white;\n    padding: 28px;\n    border-radius: 16px;\n    margin-bottom: 24px;\n">\n    <h1 style="color:white; margin:0;">\n        👤 My Account\n    </h1>\n\n    <p style="color:#E0EAF8;">\n        Your personal career workspace.\n    </p>\n</div>\n')


# ---------------------------------
# Authentication error handling
# ---------------------------------

def show_auth_error(error):

    status = getattr(
        error, "status", None
    )

    code = getattr(
        error, "code", None
    )

    if code == "email_not_confirmed":

        st.warning(
            "Please confirm your email before signing in."
        )

    elif code == "invalid_credentials":

        st.error(
            "Incorrect email or password."
        )

    elif status == 429:

        st.warning(
            "Too many requests. Please try again later."
        )

    elif isinstance(error, ValueError):

        st.error(
            "Check your Supabase authentication configuration."
        )

    else:

        st.error(
            "Authentication could not be completed. "
            "Please check your credentials and account settings."
        )


# ---------------------------------
# Current user
# ---------------------------------

user = get_current_user()


# =================================
# AUTHENTICATED ACCOUNT
# =================================

if user is not None:

    metadata = user.user_metadata or {}

    name = metadata.get("full_name", "")

    try:

        profile = get_profile()

        if profile:

            name = profile.get("full_name") or name

    except Exception:

        st.warning(
            "Profile information is temporarily unavailable."
        )

    st.success("You are signed in.")

    st.subheader(
        f"Welcome, {name or 'AI Job Radar user'}"
    )

    st.caption(str(user.email or ""))

    st.divider()

    st.subheader("Account Information")

    with st.form("profile_form"):

        full_name = st.text_input(
            "Full name",
            value=name
        )

        submitted = st.form_submit_button(
            "Update Profile",
            type="primary"
        )

    if submitted:

        if not full_name.strip():

            st.warning("Please enter your name.")

        else:

            try:

                save_profile(
                    user,
                    full_name
                )

                st.success(
                    "Profile updated successfully."
                )

            except Exception:

                st.error(
                    "Unable to save your profile."
                )

    st.divider()

    st.subheader("Your Career Workspace")

    st.page_link(
        "pages/3_Applied.py",
        label="Application Tracker",
        icon="📋"
    )

    st.page_link(
        "pages/5_Resume_Studio.py",
        label="Resume Studio",
        icon="📄"
    )

    st.info(
        "Your account is active. Permanent job and "
        "document storage will be enabled in the "
        "next development phase."
    )

    st.warning(
        "Sign out clears temporary workspace data. "
        "Download any documents or application "
        "records you want to keep first."
    )

    if st.button(
        "Sign Out",
        type="primary"
    ):

        try:

            logout_user()

        except Exception:

            pass

        st.rerun()

    st.stop()


# =================================
# GUEST ACCOUNT
# =================================

left, center, right = st.columns([1, 3, 1])

with center:

    st.subheader(
        "Welcome to AI Job Radar"
    )

    st.caption(
        "Create an account or sign in to manage "
        "your personal career workspace."
    )

    st.info(
        "Download any existing guest application "
        "records or generated documents before "
        "signing in. Switching accounts clears "
        "temporary workspace data."
    )

    login_tab, register_tab = st.tabs([
        "Sign In",
        "Create Account"
    ])

    # ---------------------------------
    # Login form
    # ---------------------------------

    with login_tab:

        with st.form(
            "login_form",
            clear_on_submit=True
        ):

            email = st.text_input(
                "Email address"
            )

            password = st.text_input(
                "Password",
                type="password"
            )

            login = st.form_submit_button(
                "Sign In",
                type="primary",
                use_container_width=True
            )

        if login:

            if not email.strip() or not password:

                st.warning(
                    "Enter your email and password."
                )

            else:

                try:

                    login_user(
                        email,
                        password
                    )

                    st.rerun()

                except Exception as error:

                    show_auth_error(error)

    # ---------------------------------
    # Registration form
    # ---------------------------------

    with register_tab:

        with st.form(
            "register_form",
            clear_on_submit=True
        ):

            full_name = st.text_input(
                "Full name"
            )

            email = st.text_input(
                "Email address"
            )

            password = st.text_input(
                "Password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm password",
                type="password"
            )

            register = st.form_submit_button(
                "Create Account",
                type="primary",
                use_container_width=True
            )

        if register:

            if not full_name.strip():

                st.warning(
                    "Please enter your full name."
                )

            elif not email.strip() or "@" not in email:

                st.warning(
                    "Please enter a valid email address."
                )

            elif len(password) < 10:

                st.warning(
                    "Use a password with at least 10 characters."
                )

            elif password != confirm_password:

                st.warning(
                    "Passwords do not match."
                )

            else:

                try:

                    user, signed_in = register_user(
                        full_name,
                        email,
                        password
                    )

                    if signed_in:

                        st.rerun()

                    else:

                        st.success(
                            "If registration is available "
                            "for this email, check your "
                            "inbox for a confirmation link. "
                            "Then return here to sign in."
                        )

                except Exception as error:

                    show_auth_error(error)

    st.divider()

    st.caption(
        "Authentication powered by Supabase."
    )
