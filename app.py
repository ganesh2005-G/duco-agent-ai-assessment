import streamlit as st

from agents.cob_agent import COBAgent

st.title("DuCO-Agent")

if st.button("Calculate Benefits"):

    agent = COBAgent()

    result = agent.calculate()

    st.subheader("Coordination of Benefits")

    st.write(result)

    st.success(
        f"Patient Out of Pocket: ₹{result['out_of_pocket']}"
    )