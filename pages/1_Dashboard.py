import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# =====================================
# BUSINESS INFO
# =====================================

business_name = "TargetWise Fashion"
business_category = "Fashion & Apparel"
business_location = "Hyderabad"

# =====================================
# HEADER
# =====================================

st.title("Market Intelligence Dashboard")

st.caption(
    f"{business_name} • {business_category} • {business_location}"
)

# =====================================
# KPI ROW
# =====================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Market Demand Index",
        "87",
        "+8%"
    )

with col2:
    st.metric(
        "Opportunity Score",
        "92",
        "High Growth"
    )

with col3:
    st.metric(
        "Search Momentum",
        "+24%",
        "Trending"
    )

with col4:
    st.metric(
        "Top Location",
        "Gachibowli",
        "Demand 92"
    )

st.markdown("---")

# =====================================
# MARKET PULSE
# =====================================

st.subheader("Market Pulse")

trend_df = pd.DataFrame(
    {
        "Month": [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun"
        ],
        "Demand Index": [
            52,
            60,
            68,
            74,
            83,
            92
        ]
    }
)

st.bar_chart(
    trend_df.set_index("Month")
)

st.markdown("---")

# =====================================
# SEARCH + LOCATION
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Search Intelligence")

    st.success("▲ Linen Shirts — Rising")
    st.success("▲ Oversized Tees — Growing")
    st.success("▲ Minimal Co-ord Sets — Peak Interest")
    st.success("▲ Streetwear India — Strong Demand")

with right:

    st.subheader("Location Intelligence")

    location_df = pd.DataFrame(
        {
            "Area": [
                "Gachibowli",
                "Jubilee Hills",
                "Madhapur",
                "Kondapur"
            ],
            "Demand": [
                92,
                88,
                84,
                79
            ],
            "Trend": [
                "▲ Rising",
                "● Stable",
                "▲ Growing",
                "▲ Emerging"
            ]
        }
    )

    st.dataframe(
        location_df,
        use_container_width=True,
        hide_index=True
    )

st.markdown("---")

# =====================================
# OPPORTUNITY ENGINE
# =====================================

st.subheader("Opportunity Engine")

with st.container():

    st.info(
        """
        **Premium Casual Wear Opportunity**

        High demand detected across Tier-2 urban
        locations with limited competition.
        """
    )

    st.info(
        """
        **Gen-Z Fashion Segment**

        Oversized and minimalist fashion continues
        outperforming traditional categories.
        """
    )

    st.info(
        """
        **Instagram Reels Growth**

        Engagement rates are 2.3x higher than
        static ad campaigns.
        """
    )

    st.warning(
        """
        **Inventory Risk Alert**

        Basic apparel inventory levels exceed
        projected demand.
        """
    )

st.markdown("---")

# =====================================
# QUICK ACCESS
# =====================================

st.subheader("Quick Access")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.page_link(
        "pages/2_Analytics.py",
        label="Analytics"
    )

with col2:
    st.page_link(
        "pages/3_AI_Insights.py",
        label="AI Insights"
    )

with col3:
    st.page_link(
        "pages/4_Marketing.py",
        label="Marketing"
    )

with col4:
    st.page_link(
        "pages/5_Customers.py",
        label="Customers"
    )

