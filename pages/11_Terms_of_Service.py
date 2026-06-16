import streamlit as st

st.set_page_config(
    page_title="Terms of Service",
    page_icon="📜",
    layout="wide"
)

# =====================================
# HEADER
# =====================================

st.title("Terms of Service")

st.caption(
    "Rules and conditions for using TargetWise."
)

st.divider()

# =====================================
# TERMS CONTENT
# =====================================

st.header("1. Acceptance of Terms")

st.write(
    "By using TargetWise, you agree to these terms. "
    "If you do not agree, please do not use the platform."
)

# =====================================

st.header("2. Description of Service")

st.write("TargetWise provides:")

st.markdown("""
- Market intelligence dashboards
- AI-generated business insights
- Location and search trend analytics
""")

st.warning(
    "These insights are informational only and are not guaranteed predictions."
)

# =====================================

st.header("3. User Responsibilities")

st.write("You agree to:")

st.markdown("""
- Provide accurate business information
- Not misuse the platform or attempt to hack it
- Not resell or redistribute insights without permission
""")

# =====================================

st.header("4. Account Usage")

st.markdown("""
- You are responsible for maintaining your account security
- We may suspend accounts for misuse or abuse
""")

# =====================================

st.header("5. Service Availability")

st.write("We do not guarantee:")

st.markdown("""
- 100% uptime
- Error-free predictions
- Permanent feature availability
""")

# =====================================

st.header("6. Limitation of Liability")

st.write(
    "TargetWise is not liable for:"
)

st.markdown("""
- Business losses
- Incorrect decisions based on insights
- External market changes
""")

# =====================================

st.header("7. Modifications")

st.write(
    "We may update features, pricing, or terms at any time."
)

# =====================================

st.header("8. Termination")

st.write(
    "We reserve the right to:"
)

st.markdown("""
- Suspend accounts violating policies
- Remove access without prior notice in extreme cases
""")

# =====================================

st.header("9. Contact")

st.info("support@targetwise.ai")

# =====================================
# BACK BUTTON
# =====================================

st.divider()

if st.button("← Back to Settings"):
    st.switch_page("pages/9_Settings.py")