import streamlit as st

st.set_page_config(
    page_title="Privacy Policy",
    page_icon="🔒",
    layout="wide"
)

# =====================================
# HEADER
# =====================================

st.title("Privacy Policy")

st.caption(
    "How TargetWise collects, uses, and protects your information."
)

st.divider()

# =====================================
# LEGAL CONTENT
# =====================================

st.header("1. Information We Collect")

st.write(
    "We collect the following information to provide personalized market intelligence:"
)

st.markdown("""
- Business name and owner details
- Email address
- Business category and location
- Usage data (pages visited, features used)
- Device and browser information (basic analytics)
""")

# =====================================

st.header("2. How We Use Your Data")

st.write("We use your data to:")

st.markdown("""
- Generate AI-powered market insights
- Personalize dashboards and recommendations
- Improve search, location, and trend intelligence
- Send optional product updates and notifications
""")

# =====================================

st.header("3. Data Sharing")

st.write(
    "**We do not sell your data.**"
)

st.write(
    "We may share limited data only with:"
)

st.markdown("""
- Secure cloud hosting providers
- Analytics tools (for performance improvement)
""")

# =====================================

st.header("4. Data Security")

st.write(
    "We use standard security practices to protect your data, including:"
)

st.markdown("""
- Encrypted database storage
- Secure login authentication
- Access control systems
""")

# =====================================

st.header("5. Your Rights")

st.write("You can:")

st.markdown("""
- Update your profile anytime
- Request account deletion
- Access your stored data
""")

# =====================================

st.header("6. Cookies")

st.write("We use cookies to:")

st.markdown("""
- Keep you logged in
- Improve user experience
- Track basic usage analytics
""")

# =====================================

st.header("7. Changes to Policy")

st.write(
    "We may update this policy from time to time. Changes will be reflected in the app."
)

# =====================================

st.header("8. Contact")

st.write(
    "For privacy concerns, contact:"
)

st.info("support@targetwise.ai")

# =====================================
# BACK BUTTON
# =====================================

st.divider()

if st.button("← Back to Settings"):
    st.switch_page("pages/9_Settings.py")