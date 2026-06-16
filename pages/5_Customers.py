import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# =====================================
# HEADER
# =====================================

st.title("Customer Intelligence")
st.caption("Customer Behavior & Segmentation Insights")

# =====================================
# SEGMENT OVERVIEW
# =====================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "High Spenders",
        "184",
        "14% of base"
    )

with col2:
    st.metric(
        "Repeat Customers",
        "961",
        "38% retention"
    )

with col3:
    st.metric(
        "At-Risk Customers",
        "127",
        "60+ days inactive"
    )

with col4:
    st.metric(
        "Seasonal Buyers",
        "342",
        "Peak detected"
    )

st.markdown("---")

# =====================================
# CUSTOMER BEHAVIOR
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Customer Behavior Trends")

    behavior_df = pd.DataFrame(
        {
            "Month": [
                "Jan",
                "Feb",
                "Mar",
                "Apr",
                "May",
                "Jun"
            ],
            "Repeat Customers": [
                220,
                260,
                310,
                360,
                430,
                510
            ],
            "High Spenders": [
                80,
                95,
                110,
                128,
                150,
                184
            ]
        }
    )

    st.line_chart(
        behavior_df.set_index("Month")
    )

with right:

    st.subheader("Segment Performance")

    segment_df = pd.DataFrame(
        {
            "Segment": [
                "High Spenders",
                "Repeat Customers",
                "Seasonal Buyers",
                "First-Time Buyers"
            ],
            "Average Spend": [
                "₹8,400",
                "₹4,200",
                "₹2,900",
                "₹1,350"
            ]
        }
    )

    st.dataframe(
        segment_df,
        hide_index=True,
        use_container_width=True
    )

st.markdown("---")

# =====================================
# LOCATION INSIGHTS
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Customer Location Breakdown")

    location_df = pd.DataFrame(
        {
            "Location": [
                "Koramangala",
                "Indiranagar",
                "Whitefield",
                "HSR Layout",
                "Electronic City"
            ],
            "Customer Value": [
                "High",
                "High",
                "Growing",
                "Medium",
                "Emerging"
            ]
        }
    )

    st.dataframe(
        location_df,
        hide_index=True,
        use_container_width=True
    )

with right:

    st.subheader("Location Signals")

    st.success("""
**High Value Zone**

Koramangala customers spend 28% above average.
""")

    st.info("""
**Emerging Demand**

Whitefield customer growth increased 16% this month.
""")

    st.warning("""
**Low Conversion Zone**

Electronic City traffic is increasing but purchases remain low.
""")

st.markdown("---")

# =====================================
# AI CUSTOMER INSIGHTS
# =====================================

st.subheader("AI Customer Insights")

st.success(
    "High spenders respond best to premium product launches and exclusive offers."
)

st.success(
    "Repeat customers show highest engagement through WhatsApp campaigns."
)

st.warning(
    "Churn risk increased by 22% among customers inactive for 45+ days."
)

st.info(
    "Seasonal buyers are likely to return within the next 30 days."
)

st.markdown("---")

# =====================================
# MARKETING RECOMMENDATIONS
# =====================================

st.subheader("Marketing Recommendations by Segment")

marketing_df = pd.DataFrame(
    {
        "Segment": [
            "High Spenders",
            "Repeat Customers",
            "At-Risk Customers",
            "Seasonal Buyers"
        ],
        "Best Platform": [
            "Instagram",
            "WhatsApp",
            "Email",
            "Instagram"
        ],
        "Campaign Type": [
            "Premium Launch",
            "Retention",
            "Win-Back Campaign",
            "Promotional Offers"
        ],
        "Budget Priority": [
            "High",
            "High",
            "Medium",
            "Medium"
        ]
    }
)

st.dataframe(
    marketing_df,
    hide_index=True,
    use_container_width=True
)

st.markdown("---")

# =====================================
# INTELLIGENCE CENTER
# =====================================

st.subheader("Customer Intelligence Modules")

col1, col2, col3 = st.columns(3)

with col1:
    st.page_link(
        "pages/6_Market_Pulse.py",
        label="📈 Market Pulse"
    )

with col2:
    st.page_link(
        "pages/7_Search_Intelligence.py",
        label="🔍 Search Intelligence"
    )

with col3:
    st.page_link(
        "pages/8_Location_Intelligence.py",
        label="📍 Location Intelligence"
    )