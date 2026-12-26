import hmac
from datetime import datetime, timezone

import streamlit as st

from src.frontend.api_client import APIClient
from src.frontend.config import get_config_value


TEST_CASES = {
    "Backend Health": {
        "endpoint": "/api/v1/health",
        "expected_status": "healthy",
    },
    "Backend Liveness": {
        "endpoint": "/api/v1/live",
        "expected_status": "alive",
    },
    "Backend Readiness": {
        "endpoint": "/api/v1/ready",
        "expected_status": "ready",
    },
    "System Information": {
        "endpoint": "/api/v1/system/info",
        "expected_status": None,
    },
}


def authenticate_admin() -> bool:

    expected_password = get_config_value(
        "QA_ADMIN_PASSWORD"
    )

    if not expected_password:
        st.error(
            "QA dashboard access is disabled. "
            "Configure QA_ADMIN_PASSWORD."
        )
        return False

    if st.session_state.get("qa_authenticated"):
        return True

    with st.form("qa_login"):
        password = st.text_input(
            "QA Administrator Password",
            type="password",
        )

        submitted = st.form_submit_button(
            "Unlock QA Dashboard"
        )

    if submitted:
        if hmac.compare_digest(
            password,
            expected_password,
        ):
            st.session_state.qa_authenticated = True
            st.rerun()
        else:
            st.error("Invalid administrator password")

    return False


def execute_tests() -> list[dict]:

    client = APIClient()
    results = []

    for test_name, config in TEST_CASES.items():

        result = client.get(config["endpoint"])

        expected_status = config["expected_status"]

        if expected_status is None:
            passed = (
                "application" in result
                and "version" in result
            )
        else:
            passed = (
                result.get("status")
                == expected_status
            )

        results.append(
            {
                "test_name": test_name,
                "status": (
                    "PASS" if passed else "FAIL"
                ),
                "timestamp": datetime.now(
                    timezone.utc
                ).isoformat(),
                "response": result,
            }
        )

    return results


def render_qa_dashboard():

    st.title("QA / Test Dashboard")

    st.caption(
        "Enterprise Agentic RAG | Phase 1"
    )

    if not authenticate_admin():
        st.stop()

    if st.button("Logout QA Administrator"):
        st.session_state.qa_authenticated = False
        st.rerun()

    st.divider()

    st.subheader("Phase 1 Validation")

    st.write(
        "Execute connectivity and API checks "
        "against the deployed FastAPI backend."
    )

    if "qa_results" not in st.session_state:
        st.session_state.qa_results = []

    if st.button(
        "Run Phase 1 Tests",
        type="primary",
    ):
        with st.spinner("Running tests..."):
            st.session_state.qa_results = (
                execute_tests()
            )

    results = st.session_state.qa_results

    if not results:
        st.info("No tests executed yet.")
        return

    passed = sum(
        result["status"] == "PASS"
        for result in results
    )

    failed = len(results) - passed

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tests", len(results))
    col2.metric("Passed", passed)
    col3.metric("Failed", failed)

    st.divider()

    for result in results:

        if result["status"] == "PASS":
            st.success(
                f"{result['test_name']}: PASS"
            )
        else:
            st.error(
                f"{result['test_name']}: FAIL"
            )

        with st.expander(
            f"Details: {result['test_name']}"
        ):
            st.json(result)

    st.download_button(
        label="Download Test Report",
        data=__import__("json").dumps(
            results,
            indent=2,
        ),
        file_name="phase1_test_report.json",
        mime="application/json",
    )