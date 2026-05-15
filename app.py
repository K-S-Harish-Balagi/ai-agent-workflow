import streamlit as st

from workflow.classifier import classify_request
from workflow.extractor import extract_information
from workflow.validator import validate_request
from workflow.risk import assess_risk
from workflow.recommender import recommend_action

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Agent Workflow Dashboard",
    page_icon="🤖",
    layout="wide"
)

# ---------------- HEADER ---------------- #

st.title("🤖 AI Agent Workflow Dashboard")
st.caption("Enterprise Business Request Intelligence System")

st.markdown("""
This system automatically:
✔ Classifies incoming requests  
✔ Extracts structured information  
✔ Validates completeness  
✔ Assesses risk/priority  
✔ Recommends next action  
""")

# ---------------- INPUT ---------------- #

request_text = st.text_area(
    "📩 Enter Business Request",
    height=220,
    placeholder="Paste email / ticket / complaint here..."
)

process = st.button("🚀 Process Request")

# ---------------- PROCESS FLOW ---------------- #

if process:

    if not request_text.strip():
        st.error("Please enter a valid request")
        st.stop()

    with st.spinner("Running AI workflow..."):

        # Step 1: Classification
        request_type = classify_request(request_text)

        # Step 2: Extraction
        extracted_data = extract_information(request_text)

        # Step 3: Validation
        validation = validate_request(request_type, extracted_data)

        # Step 4: Risk
        risk = assess_risk(request_type, extracted_data)

        # Step 5: Recommendation
        action = recommend_action(request_type, validation, risk)

    # ---------------- KPI DASHBOARD ---------------- #

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📌 Request Type", request_type)

    with col2:
        st.metric("⚠️ Priority", risk.get("priority", "N/A"))

    with col3:
        st.metric("📋 Validation", validation.get("status", "N/A"))

    with col4:
        st.metric("🎯 Action Ready", "YES" if validation.get("status") == "Complete" else "NO")

    st.divider()

    # ---------------- MAIN DASHBOARD ---------------- #

    left, right = st.columns(2)

    with left:

        st.subheader("📦 Extracted Information")
        st.json(extracted_data)

        st.subheader("📋 Validation Report")
        st.json(validation)

    with right:

        st.subheader("📊 Risk Analysis")

        if risk["priority"] == "High":
            st.error(f"🔴 {risk['priority']} Priority")
        elif risk["priority"] == "Medium":
            st.warning(f"🟠 {risk['priority']} Priority")
        else:
            st.success(f"🟢 {risk['priority']} Priority")

        st.write("Reason:", risk.get("reason", "N/A"))

        st.subheader("🎯 Recommended Action")
        st.success(action)

    st.divider()

    # ---------------- WORKFLOW TRACE ---------------- #

    st.subheader("🧭 Workflow Execution Trace")

    workflow_steps = [
        "Request received",
        "LLM classification completed",
        "Entity extraction completed",
        "Validation executed",
        "Risk assessment completed",
        "Recommendation generated"
    ]

    for i, step in enumerate(workflow_steps, 1):
        st.write(f"{i}. {step} ✓")

    st.divider()

    # ---------------- FOOTER ---------------- #

    st.caption("AI Agent Workflow System | Powered by LLM-based Processing")