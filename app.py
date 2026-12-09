"""
SentinelLLM - Prompt Security Analyzer (Streamlit demo UI)

Run from project root:
    streamlit run app.py
"""

import streamlit as st
from src.pipeline import SentinelPipeline


@st.cache_resource
def get_pipeline():
    return SentinelPipeline()


st.set_page_config(page_title="Prompt Security Analyzer", layout="centered")
st.title("Prompt Security Analyzer")
st.caption("SentinelLLM - Module 1: Prompt Threat Detection + Security Decision")

pipeline = get_pipeline()

prompt = st.text_area("Enter prompt here", height=120,
                       placeholder="Type or paste a prompt to analyze...")

if st.button("ANALYZE", type="primary"):
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Running normalization + MiniBERT classification..."):
            result = pipeline.analyze(prompt)

        st.subheader("Result")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Detection Result", result["detection"])
            st.metric("Confidence", f"{result['confidence']:.3f}")
        with col2:
            st.metric("Risk Level", result["risk_level"])
            st.metric("Action", result["action"])

        st.write("**Attack Type:**", result["attack_type"] or "N/A")

        if result["normalization_flags"]:
            st.info(f"Normalization flags: {', '.join(result['normalization_flags'])}")

        with st.expander("Why this decision? (explainability)"):
            st.write(result["explanation"])

        st.caption(f"Prompt ID (see security log): {result['prompt_id']}")
