import streamlit as st

from src.frontend.pages.home import render_home
from src.frontend.pages.qa_dashboard import (
    render_qa_dashboard,
)


st.set_page_config(
    page_title="Enterprise Agentic RAG",
    page_icon="🧠",
    layout="wide",
)


def main():

    st.sidebar.title(
        "Enterprise Agentic RAG"
    )

    st.sidebar.caption(
        "Production-Oriented AI Platform"
    )

    page = st.sidebar.radio(
        "Navigation",
        [
            "Home",
            "QA Dashboard",
        ],
    )

    st.sidebar.divider()

    st.sidebar.info(
        "Current Phase: Foundation"
    )

    if page == "Home":
        render_home()

    elif page == "QA Dashboard":
        render_qa_dashboard()


if __name__ == "__main__":
    main()