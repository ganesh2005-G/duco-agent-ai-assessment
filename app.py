import streamlit as st

from agents.document_agent import DocumentAgent
from agents.auth_agent import AuthAgent
from agents.cob_agent import COBAgent
from utils.visualizer import create_chart

st.title("DuCO-Agent")

if st.button("Run Full Assessment"):

    # MRI Parsing
    doc_agent = DocumentAgent()

    text = doc_agent.read_mri_report(
        "data/aarav_mri_report.pdf"
    )

    st.subheader("MRI Findings")
    st.write(text)

    # COB Calculation
    cob = COBAgent()

    result = cob.calculate()

    # Create Cost Flow Chart
    create_chart(
        result["primary_paid"],
        result["secondary_paid"],
        result["out_of_pocket"]
    )

    st.subheader("Cost Breakdown")
    st.write(result)

    st.subheader("Cost Flow")
    st.image("outputs/cost_flow.png")

    # Pre-Authorization Letter
    auth = AuthAgent()

    letter = auth.generate()

    st.subheader("Pre Authorization Letter")
    st.text(letter)