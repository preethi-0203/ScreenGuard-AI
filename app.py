
import streamlit as st
import pandas as pd
from datetime import datetime

from detector import detect_sensitive_information
from risk_engine import calculate_risk, mask_sensitive_text

# CONFIGURATION
MAX_INPUT_BYTES = 100 * 1024

st.set_page_config(
    page_title="ScreenGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# SESSION STATE
if "history" not in st.session_state:
    st.session_state.history = []

if "last_scan" not in st.session_state:
    st.session_state.last_scan = None

if "navigation_target" not in st.session_state:
    st.session_state.navigation_target = "Dashboard"


# NAVIGATION CALLBACKS
def go_to_scanner():
    st.session_state.navigation_target = "Scanner"


def go_to_history():
    st.session_state.navigation_target = "Scan History"


# STYLING
st.markdown("""
<style>
.stApp {
    background-color: #101827;
}
[data-testid="stSidebar"] {
    background-color: #172235;
}
.block-container {
    padding-top: 2rem;
}
.metric-card {
    background: #1b2a40;
    border: 1px solid #33465f;
    padding: 20px;
    border-radius: 12px;
    min-height: 105px;
}
.metric-label {
    color: #94a3b8;
    font-size: 14px;
}
.metric-value {
    color: #f8fafc;
    font-size: 27px;
    font-weight: 700;
    margin-top: 8px;
}
.hero {
    background: linear-gradient(120deg, #172c48, #183c55);
    padding: 28px;
    border-radius: 16px;
    border: 1px solid #31516c;
    margin-bottom: 25px;
}
.hero-title {
    font-size: 32px;
    font-weight: 750;
    color: #f8fafc;
}
.hero-subtitle {
    color: #cbd5e1;
}
.footer {
    text-align: center;
    color: #94a3b8;
    padding: 30px;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)


# HELPER FUNCTIONS
def show_metric(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_footer():
    st.markdown(
        '<div class="footer">ScreenGuard AI | '
        'Sensitive Information Detection and Risk Assessment</div>',
        unsafe_allow_html=True
    )


# SIDEBAR
with st.sidebar:
    st.markdown("# 🛡️ ScreenGuard AI")
    st.caption("AI-Powered Security Dashboard")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Scanner", "Scan History", "Model Information"],
        key="navigation_target"
    )

    st.divider()
    st.markdown("### SYSTEM STATUS")
    st.success("Application running")
    st.caption("Text-based sensitive information scanner")
    st.divider()
    st.caption("Version 1.0")
    st.caption("Built with Python and Streamlit")


# HEADER
st.markdown("""
<div class="hero">
    <div style="color:#60a5fa;font-size:13px;font-weight:bold;">
        INTELLIGENT SECURITY SYSTEM
    </div>
    <div class="hero-title">🛡️ ScreenGuard AI</div>
    <div class="hero-subtitle">
        Detect exposed sensitive information, assess security risks
        and protect text through automatic masking.
    </div>
</div>
""", unsafe_allow_html=True)


# DASHBOARD
if page == "Dashboard":

    st.header("Security Dashboard")
    st.write("Monitor scanning activity and review detection results.")

    total_scans = len(st.session_state.history)
    total_detected = sum(
        item["count"] for item in st.session_state.history
    )
    latest_risk = (
        st.session_state.history[-1]["risk"]
        if st.session_state.history else "No scans"
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        show_metric("TOTAL SCANS", total_scans)
    with c2:
        show_metric("DETECTED ITEMS", total_detected)
    with c3:
        show_metric("LATEST RISK", latest_risk)

    st.write("")
    st.subheader("Quick Actions")

    c1, c2 = st.columns(2)

    with c1:
        st.info(
            "**Sensitive Information Scanner**\n\n"
            "Scan text for emails, phone numbers, passwords and API keys."
        )
        st.button(
            "Open Scanner",
            use_container_width=True,
            on_click=go_to_scanner
        )

    with c2:
        st.info(
            "**Scan History**\n\n"
            "Review previous scans and download privacy-safe records."
        )
        st.button(
            "View History",
            use_container_width=True,
            on_click=go_to_history
        )

    st.subheader("Detection Categories")

    st.dataframe(
        pd.DataFrame({
            "Category": ["Email", "Phone", "Credential", "Non-sensitive"],
            "Risk Level": ["Medium", "High", "Critical", "Low"]
        }),
        width="stretch",
        hide_index=True
    )

    if st.session_state.history:
        st.subheader("Recent Activity")
        st.dataframe(
            pd.DataFrame(st.session_state.history[-5:][::-1]),
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No scanning activity yet. Open the Scanner to begin.")

    show_footer()


# SCANNER
elif page == "Scanner":

    st.header("Sensitive Information Scanner")
    st.write("Enter text to identify exposed sensitive information.")

    with st.container(border=True):
        user_text = st.text_area(
            "Enter text to scan",
            height=220,
            max_chars=MAX_INPUT_BYTES,
            placeholder=(
                "Email: student@example.com\n"
                "Phone: +91 98765 43210\n"
                "API_KEY=DEMO_SECRET_123"
            )
        )

        input_size = len(user_text.encode("utf-8"))
        st.caption(
            f"Input size: {input_size:,} / {MAX_INPUT_BYTES:,} bytes"
        )

        scan_button = st.button(
            "🔍 Scan Text",
            type="primary",
            use_container_width=True
        )

    if scan_button:
        if not user_text.strip():
            st.warning("Please enter some text before scanning.")

        elif input_size > MAX_INPUT_BYTES:
            st.error("Input exceeds the maximum allowed size of 100 KB.")

        else:
            try:
                findings = detect_sensitive_information(user_text)
                risk = calculate_risk(findings)
                masked_text = mask_sensitive_text(user_text, findings)

                scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                st.session_state.history.append({
                    "time": scan_time,
                    "risk": risk["level"],
                    "count": len(findings)
                })

                st.session_state.last_scan = {
                    "findings": findings,
                    "risk": risk,
                    "masked_text": masked_text,
                    "time": scan_time
                }

            except Exception:
                st.error(
                    "Scanning failed. Please check your input and try again."
                )

    result = st.session_state.last_scan

    if result:
        st.divider()
        st.subheader("Scan Results")

        c1, c2, c3 = st.columns(3)

        with c1:
            show_metric("DETECTED ITEMS", len(result["findings"]))
        with c2:
            show_metric("RISK LEVEL", result["risk"]["level"])
        with c3:
            show_metric("RISK SCORE", result["risk"]["score"])

        level = result["risk"]["level"]

        if level == "Critical":
            st.error(result["risk"]["recommendation"])
        elif level in ["High", "Medium"]:
            st.warning(result["risk"]["recommendation"])
        else:
            st.success(result["risk"]["recommendation"])

        st.subheader("Detected Information")

        if result["findings"]:
            safe_results = [
                {
                    "Type": item["type"],
                    "Detected Value": "[REDACTED]",
                    "Risk": item["risk"],
                    "Method": item["method"],
                    "Start": item["start"],
                    "End": item["end"]
                }
                for item in result["findings"]
            ]

            st.dataframe(
                pd.DataFrame(safe_results),
                width="stretch",
                hide_index=True
            )
        else:
            st.success("No sensitive information detected.")

        st.subheader("Protected Text Preview")
        st.code(result["masked_text"], language="text")

        st.download_button(
            "⬇️ Download Masked Text",
            data=result["masked_text"],
            file_name="screenguard_masked.txt",
            mime="text/plain",
            width="stretch"
        )

        st.caption(f"Last scanned: {result['time']}")

    show_footer()


# =====================================================
# SCAN HISTORY
# =====================================================

elif page == "Scan History":

    st.header("Scan History")

    st.info(
        "Original input text and detected sensitive values "
        "are not stored in scan history."
    )

    if st.session_state.history:

        # Create history DataFrame
        history_df = pd.DataFrame(
            st.session_state.history[::-1]
        )

        # Ensure required columns exist
        required_columns = ["time", "risk", "count"]

        for column in required_columns:
            if column not in history_df.columns:
                history_df[column] = 0 if column == "count" else ""

        # Convert count safely to numeric
        history_df["count"] = pd.to_numeric(
            history_df["count"],
            errors="coerce"
        ).fillna(0).astype(int)

        # Calculate totals
        total_scans = len(history_df)
        total_detections = int(history_df["count"].sum())

        # Summary metrics
        c1, c2 = st.columns(2)

        with c1:
            show_metric("TOTAL SCANS", total_scans)

        with c2:
            show_metric("TOTAL DETECTIONS", total_detections)

        st.divider()

        # Activity records
        st.subheader("Activity Records")

        st.dataframe(
            history_df[required_columns],
            width="stretch",
            hide_index=True
        )

        # Download history
        csv_data = history_df[required_columns].to_csv(
            index=False
        )

        st.download_button(
            label="⬇️ Download History CSV",
            data=csv_data,
            file_name="screenguard_history.csv",
            mime="text/csv",
            width="stretch"
        )

        st.divider()

        # Clear history
        if st.button(
            "🗑️ Clear Scan History",
            width="stretch"
        ):
            st.session_state.history = []
            st.session_state.last_scan = None
            st.rerun()

    else:
        st.info("No scans performed in this session yet.")

    show_footer()



# MODEL INFORMATION
elif page == "Model Information":

    st.header("Machine Learning & Detection")

    st.write(
        "ScreenGuard AI combines pattern-based detection "
        "with machine learning classification."
    )

    st.subheader("Detection Architecture")

    st.markdown("""
    1. Input: User enters text.
    2. Pattern Detection: Regex identifies known sensitive formats.
    3. ML Classification: Provides fallback classification.
    4. Risk Assessment: Findings receive risk scores.
    5. Masking: Sensitive values are replaced with `[MASKED]`.
    6. Output: Findings and protected text are displayed.
    """)

    st.divider()
    st.subheader("Machine Learning Models")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### Logistic Regression")
        st.write(
            "Primary classification model using word-level "
            "and character-level TF-IDF features."
        )

    with c2:
        st.markdown("### Random Forest")
        st.write("Comparison model trained on the same dataset split.")

    st.divider()
    st.subheader("Evaluation Results")

    st.caption(
        "Group-based synthetic test-set results; "
        "not a guarantee of real-world performance."
    )

    st.dataframe(
        pd.DataFrame({
            "Metric": ["Accuracy", "Precision", "Recall", "F1 Score"],
            "Logistic Regression": ["100%"] * 4,
            "Random Forest": ["100%"] * 4
        }),
        width="stretch",
        hide_index=True
    )

    st.warning(
        "The evaluation uses synthetic examples. "
        "Perfect test scores do not establish real-world accuracy."
    )

    st.divider()
    st.subheader("Dataset Information")

    st.dataframe(
        pd.DataFrame({
            "Category": ["Email", "Phone", "Credential", "Non-sensitive"],
            "Examples": [200, 200, 200, 200]
        }),
        width="stretch",
        hide_index=True
    )

    show_metric("TOTAL DATASET RECORDS", 800)

    st.divider()
    st.subheader("Risk Categories")

    st.dataframe(
        pd.DataFrame({
            "Category": ["Email", "Phone", "Credential", "Non-sensitive"],
            "Risk Level": ["Medium", "High", "Critical", "Low"]
        }),
        width="stretch",
        hide_index=True
    )

    st.divider()
    st.subheader("Security Limitations")

    st.markdown("""
    - Detection is not guaranteed for every secret format.
    - False positives and false negatives are possible.
    - ML evaluation currently uses a synthetic dataset.
    - The application scans pasted text only.
    - It does not monitor or block live screen sharing.
    - Scan history is session-based.
    - Risk scores are application-defined estimates.
    """)

    show_footer()
