import streamlit as st

st.set_page_config(
    page_title="Bank AI Control",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for dark sidebar + styling
st.markdown("""
<style>
/* Sidebar dark theme */
[data-testid="stSidebar"] {
    background-color: #0f1c2e;
}
[data-testid="stSidebar"] * {
    color: rgba(255,255,255,0.75) !important;
}
[data-testid="stSidebar"] .stRadio label {
    color: rgba(255,255,255,0.75) !important;
    font-size: 14px;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.1);
}
/* Metric cards */
[data-testid="stMetric"] {
    background: #f8f9fb;
    border-radius: 8px;
    padding: 16px;
    border: 0.5px solid #e5e7eb;
}
/* Hide default footer */
footer { visibility: hidden; }
/* Badge styling */
.badge-red   { background:#fcebeb; color:#a32d2d; padding:2px 8px; border-radius:6px; font-size:12px; font-weight:500; }
.badge-amber { background:#faeeda; color:#854f0b; padding:2px 8px; border-radius:6px; font-size:12px; font-weight:500; }
.badge-green { background:#eaf3de; color:#3b6d11; padding:2px 8px; border-radius:6px; font-size:12px; font-weight:500; }
.badge-blue  { background:#e6f1fb; color:#185fa5; padding:2px 8px; border-radius:6px; font-size:12px; font-weight:500; }
</style>
""", unsafe_allow_html=True)

# ---- Sidebar navigation ----
with st.sidebar:
    st.markdown("### 🏦 Bank AI Control")
    st.markdown("---")
    page = st.radio(
        "Navigation",
        ["📊 Dashboard", "💳 Transactions", "📁 Cases", "🔍 Audit Log", "⬆️ Upload & Run"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown(
        "<small style='color:rgba(255,255,255,0.35)'>🟢 System Operational</small>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<small style='color:rgba(255,255,255,0.25)'>Risk Officer Terminal</small>",
        unsafe_allow_html=True,
    )

# ---- Route pages ----
if page == "📊 Dashboard":
    from pages import dashboard
    dashboard.show()
elif page == "💳 Transactions":
    from pages import transactions
    transactions.show()
elif page == "📁 Cases":
    from pages import cases
    cases.show()
elif page == "🔍 Audit Log":
    from pages import audit
    audit.show()
elif page == "⬆️ Upload & Run":
    from pages import upload
    upload.show()
