
import streamlit as st
import json
import os

from app.workflow import traceops_workflow
from app.remediation import execute_remediation
from agents.verification_agent import verify_resolution
from app.anomaly_detector import detect_anomalies

# PAGE CONFIGURATION
st.set_page_config(
    page_title="TraceOps",
    page_icon="T",
    layout="wide"
)


# CUSTOM DARK THEME
st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
}

h1, h2, h3, p, label {
    color: #f1f5f9;
}

[data-testid="stMetric"] {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 12px;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# DASHBOARD HEADER
st.title("TraceOps")

st.subheader(
    "AI-Powered Incident Investigation & Resolution System"
)

st.divider()


# LOAD INCIDENT LOGS
log_file = "logs/application.log"
incidents = []

if os.path.exists(log_file):

    with open(log_file, "r") as file:

        for line in file:

            if line.strip():
                incidents.append(json.loads(line))


# SYSTEM OVERVIEW
st.header("System Overview")

if incidents:

    critical_count = sum(
        1 for incident in incidents
        if incident["http_code"] >= 500
    )

    latest = incidents[-1]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Incidents",
        len(incidents)
    )

    col2.metric(
        "Critical Incidents",
        critical_count
    )

    col3.metric(
        "Latest Service",
        latest["service"]
    )

else:

    st.info("No incidents found. Generate an incident first.")


st.divider()


# LATEST INCIDENT
st.header("Latest Incident")

if incidents:

    st.write("Service:", latest["service"])
    st.write("Error:", latest["error"])
    st.write("HTTP Status:", latest["http_code"])
    st.write("Status:", latest["status"])

    if latest["http_code"] >= 500:
        st.error("Critical incident detected.")

    elif latest["status"] == "ERROR":
        st.warning("Incident detected.")

    else:
        st.success("Service is reporting a healthy status.")


st.divider()

# ML ANOMALY DETECTION
st.header("ML Anomaly Detection")

if len(incidents) >= 5:

    anomaly_results = detect_anomalies(incidents)

    st.dataframe(
        anomaly_results[["service", "http_code", "anomaly_status"]],
        use_container_width=True
    )

    anomaly_count = (
        anomaly_results["anomaly_status"] == "ANOMALY"
    ).sum()

    st.metric("Detected Anomalies", int(anomaly_count))

    normal_count = (
        anomaly_results["anomaly_status"] == "NORMAL"
    ).sum()

    col1, col2 = st.columns(2)

    col1.metric("Normal Records", int(normal_count))
    col2.metric("Anomalous Records", int(anomaly_count))
    st.subheader("Anomaly Distribution")

    chart_data = anomaly_results["anomaly_status"].value_counts()

    st.bar_chart(chart_data)
    st.subheader("Service Response Time")

    response_data = anomaly_results[
        ["timestamp", "response_time_ms"]
    ].set_index("timestamp")

    st.line_chart(response_data)
    st.subheader("CPU Usage Monitoring")

    cpu_data = anomaly_results[
        ["timestamp", "cpu_usage"]
    ].set_index("timestamp")

    st.line_chart(cpu_data)
else:
    st.info("At least 5 incident records are required for ML anomaly detection.")


# INCIDENT SEVERITY DISTRIBUTION
st.header("Incident Severity Distribution")

severity_data = {
    "Critical": sum(1 for i in incidents if i["http_code"] >= 500),
    "Normal": sum(1 for i in incidents if i["http_code"] < 500)
}

st.bar_chart(severity_data)


# INCIDENT HISTORY
st.header("Incident History")

if incidents:

    st.dataframe(
        incidents,
        use_container_width=True
    )

else:

    st.info("Incident history is currently empty.")


st.divider()


# AI INVESTIGATION
st.header("AI Incident Investigation")

if st.button(
    "Run AI Investigation",
    disabled=not incidents
):

    st.session_state.pop("result", None)
    st.session_state.pop("remediation_status", None)
    st.session_state.pop("verification", None)

    with st.spinner("AI agents are investigating..."):

        initial_state = {
            "incident": latest,
            "service_status": latest["status"]
        }

        try:

            result = traceops_workflow.invoke(initial_state)

            st.session_state["result"] = result

        except Exception as error:

            st.error(
                "Investigation failed. Please try again later."
            )

            st.exception(error)


# DISPLAY INVESTIGATION RESULTS
if "result" in st.session_state:

    result = st.session_state["result"]

    st.divider()

    st.header("Investigation Results")

    st.subheader("Incident Priority")

    st.write(result["priority"])

    st.subheader("Investigation Findings")

    st.write(
        result["investigation"]["suspected_cause"]
    )

    st.subheader("Root Cause Analysis")

    st.write(
        result["root_cause"]["root_cause"]
    )

    st.write(
        "Confidence:",
        result["root_cause"]["confidence"]
    )

    st.subheader("Recommended Resolution")

    st.write(
        result["resolution"]["suggested_solution"]
    )


# HUMAN APPROVAL
if "result" in st.session_state:

    st.divider()

    st.header("Human Approval")

    st.write(
        "Review the recommended resolution before approving remediation."
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Approve Remediation"):

            with st.spinner("Executing simulated remediation..."):

                status = execute_remediation(
                    True,
                    st.session_state["result"]["resolution"]
                )

                verification = verify_resolution(status)

                st.session_state["remediation_status"] = status
                st.session_state["verification"] = verification
                st.session_state["approval_decision"] = "APPROVED"

    with col2:

        if st.button("Reject Remediation"):

            st.session_state["remediation_status"] = "NOT EXECUTED"

            st.session_state["verification"] = {
                "verification": "NOT RUN - Remediation rejected."
            }

            st.session_state["approval_decision"] = "REJECTED"


# FINAL RESULTS
if "remediation_status" in st.session_state:

    st.divider()

    st.header("Remediation Results")

    st.write(
        "Approval Decision:",
        st.session_state["approval_decision"]
    )

    st.write(
        "Service Status:",
        st.session_state["remediation_status"]
    )

    st.subheader("Final Verification")

    st.write(
        st.session_state["verification"]
    )


# FOOTER
st.divider()

st.caption(
    "TraceOps | AI-Powered Incident Investigation & Resolution System"
)

st.divider()

st.subheader("System Capabilities")

col1, col2, col3 = st.columns(3)

col1.success("AI Investigation Active")
col2.success("ML Anomaly Detection Active")
col3.success("Human Approval Enabled")
