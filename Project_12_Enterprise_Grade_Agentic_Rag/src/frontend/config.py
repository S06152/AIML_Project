import os

import streamlit as st


def get_config_value(
    name: str,
    default: str = "",
) -> str:
    try:
        value = st.secrets.get(
            name,
            os.getenv(name, default),
        )
    except Exception:
        value = os.getenv(name, default)

    return str(value)


def get_backend_url() -> str:
    return get_config_value("BACKEND_URL").rstrip("/")
