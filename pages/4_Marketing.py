import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# =====================================
# HEADER
# =====================================

st.title("Marketing")
st.caption("Campaign Performance & Growth Control Center")

# =====================================
# KPI ROW
# =====================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Revenue Generated",
        "₹8.2L",
        "+14%"
    )

with col2:
    st.metric(
        "ROAS",
        "4.3x",
        "Strong"
    )

with col3:
    st.metric(
        "Customer Acquisition Cost",
        "₹184",
        "-8%"
    )

with col4:
    st.metric(
        "Active Campaigns",
        "12",
        "+3"
    )

st.markdown("---")

# =====================================
# CAMPAIGN PERFORMANCE
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Campaign Performance")

    campaign_df = pd.DataFrame(
        {
            "Month": [
                "Jan",
                "Feb",
                "Mar",
                "Apr",
                "May",
                "Jun"
            ],
            "Ad Spend": [
                50000,
                65000,
                70000,
                90000,
                100000,
                120000
            ],
            "Revenue": [
                120000,
                145000,
                180000,
                240000,
                320000,
                420000
            ]
        }
    )

    st.line_chart(
        campaign_df.set_index("Month")
    )

with right:

    st.subheader("Top Performing Campaigns")

    campaigns = pd.DataFrame(
        {
            "Campaign": [
                "Summer Sale",
                "Reels Push",
                "Local Promo",
                "Google Search"
            ],
            "ROI": [
                "5.2x",
                "4.8x",
                "3.7x",
                "2.1x"
            ],
            "Conversions": [
                420,
                371,
                218,
                154
            ]
        }
    )

    st.dataframe(
        campaigns,
        hide_index=True,
        use_container_width=True
    )

st.markdown("---")

# =====================================
# AD SPEND + FUNNEL
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Ad Spend Breakdown")

    spend_df = pd.DataFrame(
        {
            "Channel": [
                "Instagram",
                "Google",
                "Influencers",
                "Offline"
            ],
            "Budget %": [
                45,
                30,
                15,
                10
            ]
        }
    )

    st.bar_chart(
        spend_df.set_index("Channel")
    )

with right:

    st.subheader("Customer Acquisition Funnel")

    st.info("100,000  •  Impressions")
    st.info("18,000   •  Clicks")
    st.info("4,300    •  Leads")
    st.success("1,580    •  Customers")

st.markdown("---")

# =====================================
# INSIGHTS + AI SUGGESTIONS
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Campaign Insights")

    st.success(
        "Instagram Reels outperform static creatives by 2.4x."
    )

    st.success(
        "Weekend campaigns generate 34% higher conversion rates."
    )

    st.success(
        "Micro-influencer collaborations outperform paid traffic in Tier-2 cities."
    )

    st.warning(
        "Budget leak detected in low-intent Google Ads keywords."
    )

with right:

    st.subheader("AI Budget Reallocation Suggestion")

    st.info("""
### Move Budget

**₹15,000**

From: Google Search

To: Instagram Reels

---

Expected Impact:

### +11% to +16% Conversions
""")

st.markdown("---")

# =====================================
# MARKETING RECOMMENDATIONS
# =====================================

st.subheader("Recommended Next Actions")

col1, col2, col3 = st.columns(3)

with col1:

    st.success("""
### Instagram Reels

Increase short-form video spend
for the next 14 days.
""")

with col2:

    st.info("""
### Bundle Promotion

Launch product bundles before
the weekend demand spike.
""")

with col3:

    st.warning("""
### Google Ads Audit

Pause low-performing keywords
and reallocate budget.
""")
