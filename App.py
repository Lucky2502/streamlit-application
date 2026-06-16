import streamlit as st

# =====================================
# PAGE CONFIG (MUST BE FIRST)
# =====================================
st.set_page_config(
    page_title="TargetWise",
    page_icon="🎯",
    layout="wide"
)

# =====================================
# LOAD PREMIUM THEME CSS
# =====================================
with open("targetwise-theme.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# =====================================
# PORTAL SELECTOR UI
# =====================================

st.markdown("# 🎯 TargetWise")

st.markdown("### AI-powered market intelligence platform")

st.write("")
st.write("Select how you'd like to continue.")
st.write("")

col1, col2 = st.columns(2)

# =====================================
# BUSINESS PORTAL
# =====================================

with col1:
    st.markdown("## 🏢 Business Portal")

    st.write(
        "Analytics, AI Insights, Marketing Intelligence and Growth Tools."
    )

    if st.button("Open Business Portal", use_container_width=True):
        st.switch_page("pages/1_Dashboard.py")

# =====================================
# CUSTOMER PORTAL
# =====================================

with col2:
    st.markdown("## 👤 Customer Portal")

    st.write(
        "Rewards, recommendations, offers and personalised experiences."
    )

    if st.button("Open Customer Portal", use_container_width=True):
        st.switch_page("pages/12_Customer_Dashboard.py")