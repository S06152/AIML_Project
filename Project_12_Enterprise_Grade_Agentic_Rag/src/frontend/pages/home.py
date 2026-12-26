import streamlit as st


def render_home():

    st.title("Enterprise Agentic RAG Platform")

    st.caption(
        "Multimodal Retrieval-Augmented Generation"
    )

    st.info("Current Implementation: Phase 1")

    st.subheader("Platform Architecture")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Development Phase",
            "1 / 14",
        )

    with col2:
        st.metric(
            "API Version",
            "v1",
        )

    with col3:
        st.metric(
            "Architecture",
            "Modular",
        )

    st.divider()

    st.subheader("Technology Stack")

    st.write(
        """
        **Frontend:** Streamlit

        **Backend:** FastAPI

        **AI Orchestration:** LangChain + LangGraph

        **LLM:** Groq

        **Embeddings:** Hugging Face

        **Vector Database:** ChromaDB

        **Relational Database:** PostgreSQL

        **Object Storage:** Garage

        **Cache:** Redis

        **Message Queue:** Apache Kafka

        **Agent Tools:** Wikipedia, Tavily, arXiv

        **Tool Protocol:** MCP
        """
    )

    st.warning(
        "The technologies above represent the planned "
        "platform. Only Phase 1 foundation components "
        "are implemented at this stage."
    )