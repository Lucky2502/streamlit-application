import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# =====================================
# HEADER
# =====================================

st.title("Search Intelligence")
st.caption("Search Demand & Trend Monitoring")

# =====================================
# KPI ROW
# =====================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Search Signals",
        "18,420",
        "30 Days"
    )

with col2:
    st.metric(
        "Growing Keywords",
        "24",
        "+6"
    )

with col3:
    st.metric(
        "Declining Keywords",
        "8",
        "-2"
    )

with col4:
    st.metric(
        "Opportunity Score",
        "88 / 100"
    )

st.markdown("---")

# =====================================
# SEARCH DEMAND TRENDS
# =====================================

st.subheader("Search Demand Trends")

trend_df = pd.DataFrame(
    {
        "Keyword": [
            "Linen Shirts",
            "Oversized Tees",
            "Wireless Earbuds",
            "Formal Suits",
            "Basic Apparel"
        ],
        "Growth %": [
            32,
            18,
            27,
            -22,
            4
        ]
    }
)

st.bar_chart(
    trend_df.set_index("Keyword")
)

st.markdown("---")

# =====================================
# TOP SEARCH TRENDS
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Top Search Trends")

    st.success("LINEN SHIRTS — +32%")
    st.success("OVERSIZED TEES — +18%")
    st.success("WIRELESS EARBUDS — +27%")
    st.error("FORMAL SUITS — -22%")
    st.info("BASIC APPAREL — Stable")

with right:

    st.subheader("Market Intelligence Insights")

    st.info(
        "Demand shifting toward casual wear in urban markets."
    )

    st.info(
        "Gen-Z customers prefer oversized and minimalist designs."
    )

    st.info(
        "Formal wear searches continue to decline post-pandemic."
    )

    st.info(
        "Instagram Reels drive 2.4x higher search conversion."
    )

st.markdown("---")

# =====================================
# CATEGORY BREAKDOWN
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Category Breakdown")

    category_df = pd.DataFrame(
        {
            "Category": [
                "Fashion",
                "Tech",
                "Food",
                "Accessories"
            ],
            "Status": [
                "Rising",
                "Rising",
                "Stable",
                "Rising"
            ]
        }
    )

    st.dataframe(
        category_df,
        hide_index=True,
        use_container_width=True
    )

with right:

    st.subheader("AI Opportunity Actions")

    st.success("""
**Increase Ads for Oversized Tees**

Search demand continues to grow faster than supply.
""")

    st.warning("""
**Reduce Formal Wear Inventory**

Declining search activity indicates weakening demand.
""")

    st.success("""
**Invest In Instagram Reels**

Search conversion rates outperform all other channels.
""")

st.markdown("---")

# =====================================
# SEARCH OPPORTUNITY TABLE
# =====================================

st.subheader("Keyword Opportunity Matrix")

opportunity_df = pd.DataFrame(
    {
        "Keyword": [
            "Linen Shirts",
            "Oversized Tees",
            "Wireless Earbuds",
            "Formal Suits",
            "Basic Apparel"
        ],
        "Demand": [
            "High",
            "High",
            "High",
            "Low",
            "Medium"
        ],
        "Competition": [
            "Medium",
            "Low",
            "Medium",
            "High",
            "Medium"
        ],
        "Opportunity": [
            "Strong",
            "Very Strong",
            "Strong",
            "Weak",
            "Moderate"
        ]
    }
)

st.dataframe(
    opportunity_df,
    hide_index=True,
    use_container_width=True
)

st.markdown("---")

# =====================================
# NAVIGATION
# =====================================

st.subheader("Continue Analysis")

st.page_link(
    "pages/8_Location_Intelligence.py",
    label="📍 Open Location Intelligence"
)