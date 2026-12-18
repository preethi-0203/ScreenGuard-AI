import streamlit as st
import pandas as pd
from datetime import datetime

from detector import detect_sensitive_information
from risk_engine import calculate_risk, mask_sensitive_text

st.set_page_config(
    page_title="ScreenGuard AI",
    page_icon="🛡️",
    layout="wide"
)

if "history" not in st.session_state:
    st.session_state.history = []

st.title("🛡️ ScreenGuard AI")
st.caption("AI-Powered Sensitive Information Detection and Risk Assessment System")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Choose a page",
    ["Scanner", "Scan History", "Model Information"]
)

if page == "Scanner":

    st.header("Sensitive Information Scanner")
    st.write("Paste your text below to identify exposed sensitive information.")

    user_text = st.text_area(
        "Enter text to scan",
        height=200,
        placeholder="Example: Contact student@example.com"
    )

    if st.button("Scan Text", type="primary"):

        if not user_text.strip():
            st.warning("Please enter some text.")
        else:
            findings = detect_sensitive_information(user_text)
            risk = calculate_risk(findings)
            masked_text = mask_sensitive_text(user_text, findings)

            st.session_state.history.append({
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "risk": risk["level"],
                "count": len(findings)
            })

            st.subheader("Scan Results")

            col1, col2, col3 = st.columns(3)

            col1.metric("Detected Items", len(findings))
            col2.metric("Risk Level", risk["level"])
            col3.metric("Risk Score", risk["score"])

            st.info(risk["recommendation"])

            st.subheader("Detected Information")

            if findings:
                results_df = pd.DataFrame(findings)
                st.dataframe(
                    results_df[["type", "value", "risk", "method", "start", "end"]],
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.success("No sensitive information detected.")

            st.subheader("Masked Preview")
            st.code(masked_text, language="text")

            st.download_button(
                "Download Masked Text",
                data=masked_text,
                file_name="screenguard_masked.txt",
                mime="text/plain"
            )

elif page == "Scan History":

    st.header("Scan History")

    if st.session_state.history:
        history_df = pd.DataFrame(st.session_state.history)
        st.dataframe(history_df, use_container_width=True, hide_index=True)

        st.download_button(
            "Download History CSV",
            data=history_df.to_csv(index=False),
            file_name="screenguard_history.csv",
            mime="text/csv"
        )
    else:
        st.info("No scans performed in this session yet.")

elif page == "Model Information":

    st.header("Machine Learning Models")

    st.write("ScreenGuard AI uses two classification models.")

    st.subheader("1. Logistic Regression")
    st.write("Primary model used to classify text into four categories.")

    st.subheader("2. Random Forest")
    st.write("Comparison model trained using the same dataset.")

    st.subheader("Dataset")
    st.write("200 synthetic examples across four categories:")
    st.write("- Email: 50")
    st.write("- Phone: 50")
    st.write("- Credential: 50")
    st.write("- Non-sensitive: 50")

    st.warning(
        "Evaluation scores are based on synthetic data and do not "
        "represent guaranteed real-world performance."
    )
