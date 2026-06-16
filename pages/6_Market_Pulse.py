import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# =====================================
# HEADER
# =====================================

st.title("Market Pulse")
st.caption("Real-Time Market Demand Radar")

# =====================================
# MARKET SCORE
# =====================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Market Demand Index",
        "87 / 100",
        "+5"
    )

with col2:
    st.metric(
        "Demand Growth",
        "+18%",
        "30 Days"
    )

with col3:
    st.metric(
        "Competition Level",
        "Medium"
    )

with col4:
    st.metric(
        "Opportunity Signals",
        "12",
        "+3"
    )

st.markdown("---")

# =====================================
# DEMAND TREND
# =====================================

st.subheader("Demand Trend")

demand_df = pd.DataFrame(
    {
        "Month": [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun",
            "Jul"
        ],
        "Demand Index": [
            52,
            58,
            61,
            68,
            72,
            81,
            87
        ]
    }
)

st.line_chart(
    demand_df.set_index("Month")
)

st.markdown("---")

# =====================================
# TRENDING + OPPORTUNITIES
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("What's Trending Right Now")

    st.success("Oversized Shirts — Rising Fast")
    st.success("Wireless Earbuds — Peak Search Volume")
    st.success("Cloud Kitchens — High Engagement")
    st.success("Premium Accessories — Growing Demand")
    st.error("Basic Apparel — Declining Interest")

with right:

    st.subheader("Opportunity Alerts")

    st.info("""
**High Demand + Low Competition**

Whitefield shows rising demand with fewer active competitors.
""")

    st.info("""
**Growth Opportunity**

Premium product bundles are outperforming category averages.
""")

    st.info("""
**Marketing Opportunity**

Instagram Reels engagement exceeds local benchmarks by 22%.
""")

st.markdown("---")

# =====================================
# LOCATION INTELLIGENCE
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Location Demand Rankings")

    locations = {
        "Gachibowli": 92,
        "Madhapur": 84,
        "Whitefield": 79,
        "Koramangala": 74,
        "Electronic City": 61
    }

    for location, score in locations.items():

        st.write(f"**{location}** — {score}")

        st.progress(score / 100)

with right:

    st.subheader("Market Summary")

    summary_df = pd.DataFrame(
        {
            "Metric": [
                "Highest Demand Area",
                "Fastest Growing Area",
                "Competition Pressure",
                "Trending Category",
                "Market Outlook"
            ],
            "Value": [
                "Gachibowli",
                "Whitefield",
                "Medium",
                "Electronics",
                "Positive"
            ]
        }
    )

    st.dataframe(
        summary_df,
        hide_index=True,
        use_container_width=True
    )

st.markdown("---")

# =====================================
# COMPETITIVE LANDSCAPE
# =====================================

st.subheader("Competitive Landscape")

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.metric(
        "Pressure Score",
        "62 / 100"
    )

st.info("""
Competition remains at a **medium level**.

While several businesses operate in your category,
demand growth is currently outpacing competitor expansion.
""")

competition_df = pd.DataFrame(
    {
        "Metric": [
            "Nearby Competitors",
            "Advertising Activity",
            "Pricing Competition",
            "Market Saturation"
        ],
        "Status": [
            "14 Active Businesses",
            "Medium",
            "Moderate",
            "Medium"
        ]
    }
)

st.dataframe(
    competition_df,
    hide_index=True,
    use_container_width=True
)

st.warning("""
### Why Competition Is Medium

• Competitors increased advertising activity by 12% this month.

• Prices across the market remain highly competitive.

• Demand growth is still exceeding new competitor growth.
""")

st.success("""
### How To Keep Competition Pressure Low

✓ Focus on premium bundles instead of competing on price.

✓ Expand into Whitefield where demand is rising faster than competitor presence.

✓ Improve customer retention through loyalty campaigns.

✓ Increase social media visibility before competitors gain traction.
""")

st.markdown("---")

# =====================================
# NAVIGATION
# =====================================

st.subheader("Intelligence Modules")

col1, col2 = st.columns(2)

with col1:
    st.page_link(
        "pages/7_Search_Intelligence.py",
        label="🔍 Search Intelligence"
    )

with col2:
    st.page_link(
        "pages/8_Location_Intelligence.py",
        label="📍 Location Intelligence"
    )