import streamlit as st

st.set_page_config(layout="wide")

# =====================================
# HEADER
# =====================================

st.title("Settings")
st.caption(
    "Manage your account, business profile, AI preferences, and security."
)

# =====================================
# ACCOUNT SETTINGS
# =====================================

st.subheader("Account Settings")

business_name = st.text_input(
    "Business Name",
    value="TargetWise Demo"
)

owner_name = st.text_input(
    "Owner Name",
    value="John Doe"
)

email = st.text_input(
    "Email Address",
    value="owner@targetwise.ai"
)

if st.button("Save Changes"):
    st.success("Changes saved successfully.")

st.markdown("---")

# =====================================
# BUSINESS PROFILE
# =====================================

st.subheader("Business Profile")

business_category = st.selectbox(
    "Business Category",
    [
        "Fashion",
        "Technology",
        "Food & Beverage",
        "Retail",
        "Services"
    ]
)

business_type = st.selectbox(
    "Business Type",
    [
        "Online",
        "Offline",
        "Hybrid"
    ]
)

business_location = st.text_input(
    "Business Location",
    value="Hyderabad"
)

st.markdown("---")

# =====================================
# AI PREFERENCES
# =====================================

st.subheader("AI Preferences")

insight_intensity = st.selectbox(
    "Insight Intensity",
    [
        "Low",
        "Balanced",
        "Aggressive"
    ],
    index=1
)

trend_sensitivity = st.selectbox(
    "Trend Sensitivity",
    [
        "Low",
        "Medium",
        "High"
    ],
    index=1
)

recommendation_mode = st.radio(
    "Recommendation Mode",
    [
        "Conservative",
        "Growth",
        "Aggressive"
    ],
    horizontal=True
)

st.markdown("---")

# =====================================
# NOTIFICATIONS
# =====================================

st.subheader("Notifications")

email_alerts = st.toggle(
    "Email Alerts",
    value=True
)

weekly_reports = st.toggle(
    "Weekly Market Reports",
    value=True
)

opportunity_alerts = st.toggle(
    "Opportunity Alerts",
    value=True
)

st.markdown("---")

# =====================================
# APPEARANCE
# =====================================

st.subheader("Appearance")

dark_mode = st.toggle(
    "Dark Mode",
    value=False
)

show_ai_cards = st.toggle(
    "Show AI Insight Cards",
    value=True
)

dashboard_density = st.selectbox(
    "Dashboard Density",
    [
        "Comfortable",
        "Compact"
    ]
)

st.markdown("---")

# =====================================
# PRIVACY & SECURITY
# =====================================

st.subheader("Privacy & Security")

col1, col2 = st.columns(2)

with col1:

    if st.button("Download My Data"):
        st.info(
            "Data export feature will be connected later."
        )

with col2:

    if st.button("Delete Account"):
        st.error(
            "Account deletion workflow not connected yet."
        )

st.markdown("---")

# =====================================
# LEGAL
# =====================================

st.subheader("Legal")

st.markdown("""
- Privacy Policy
- Terms of Service
""")