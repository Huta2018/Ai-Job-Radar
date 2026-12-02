import os
import base64
import json

import streamlit as st

from supabase import create_client
from streamlit.errors import StreamlitSecretNotFoundError


# ---------------------------------
# Read secure configuration
# ---------------------------------

def get_config(key):

    try:

        value = st.secrets.get(key)

        if value:
            return str(value).strip()

    except (StreamlitSecretNotFoundError, KeyError):
        pass

    return os.getenv(key, "").strip()


# ---------------------------------
# Validate public API credentials
# ---------------------------------

def get_public_key():

    key = get_config("SUPABASE_AUTH_KEY")

    if not key:

        raise ValueError(
            "SUPABASE_AUTH_KEY is not configured."
        )

    if key.startswith("sb_publishable_"):

        return key

    # Check legacy JWT key type.
    # This identifies the configured key type;
    # it is not authentication or JWT verification.

    try:

        payload = key.split(".")[1]

        payload += "=" * (-len(payload) % 4)

        claims = json.loads(
            base64.urlsafe_b64decode(payload)
        )

        if claims.get("role") == "anon":

            return key

    except Exception:
        pass

    raise ValueError(
        "Use a Supabase publishable or anon public key."
    )


# ---------------------------------
# Private per-session client
# ---------------------------------

def get_auth_client():

    if "_radar_auth_client" not in st.session_state:

        url = get_config("SUPABASE_URL")

        if not url:

            raise ValueError(
                "SUPABASE_URL is not configured."
            )

        st.session_state["_radar_auth_client"] = (
            create_client(
                url,
                get_public_key()
            )
        )

    return st.session_state["_radar_auth_client"]


# ---------------------------------
# Clear previous workspace
# ---------------------------------

def clear_workspace():

    # Remove private data before changing identity.
    for key in list(st.session_state.keys()):

        if key != "_radar_auth_client":

            del st.session_state[key]


# ---------------------------------
# Register user
# ---------------------------------

def register_user(full_name, email, password):

    client = get_auth_client()

    response = client.auth.sign_up({

        "email": email.strip(),

        "password": password,

        "options": {

            "data": {
                "full_name": full_name.strip()
            }

        }
    })

    if response.session and response.user:

        clear_workspace()

        return response.user, True

    return response.user, False


# ---------------------------------
# Login
# ---------------------------------

def login_user(email, password):

    client = get_auth_client()

    response = client.auth.sign_in_with_password({

        "email": email.strip(),

        "password": password

    })

    if not response.session or not response.user:

        raise RuntimeError(
            "Unable to establish an authenticated session."
        )

    clear_workspace()

    return response.user


# ---------------------------------
# Retrieve verified user
# ---------------------------------

def get_current_user():

    client = st.session_state.get(
        "_radar_auth_client"
    )

    if client is None:

        return None

    try:

        session = client.auth.get_session()

        if not session:

            return None

        response = client.auth.get_user()

        return response.user

    except Exception:

        return None


# ---------------------------------
# Create or update user profile
# ---------------------------------

def save_profile(user, full_name):

    client = get_auth_client()

    verified_user = get_current_user()

    if (
        verified_user is None
        or str(verified_user.id) != str(user.id)
    ):

        raise RuntimeError(
            "Authentication is required."
        )

    client.table("profiles").upsert({

        "id": str(verified_user.id),

        "full_name": full_name.strip()

    }).execute()


# ---------------------------------
# Retrieve user profile
# ---------------------------------

def get_profile():

    user = get_current_user()

    if user is None:

        return None

    client = get_auth_client()

    response = (
        client.table("profiles")
        .select("*")
        .eq("id", str(user.id))
        .limit(1)
        .execute()
    )

    if response.data:

        return response.data[0]

    return None


# ---------------------------------
# Logout and clear private data
# ---------------------------------

def logout_user():

    client = st.session_state.get(
        "_radar_auth_client"
    )

    try:

        if client is not None:

            client.auth.sign_out({
                "scope": "local"
            })

    finally:

        for key in list(st.session_state.keys()):

            del st.session_state[key]
