import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# =====================================
# HEADER
# =====================================

st.title("AI Insights")
st.caption("Strategic Business Recommendations")

# =====================================
# MAIN LAYOUT
# =====================================

left, right = st.columns([2, 1])

# =====================================
# LEFT SIDE
# =====================================

with left:

    # EXECUTIVE BRIEFING

    st.subheader("Executive Briefing")

    st.markdown("""
Demand for home office accessories has increased by **18%**
across Bengaluru and Hyderabad during the past 30 days.

Your product mix aligns with this trend, however conversion
rates remain below the local benchmark by approximately **7%**.

The strongest growth opportunity currently exists in accessory
bundles, premium upgrades and emerging residential zones.
""")

    st.success("""
**AI Recommendation**

Increase Instagram Reels investment and launch bundled offers before the upcoming weekend.
""")

    st.markdown("---")

    # RECOMMENDED ACTIONS

    st.subheader("Recommended Actions")

    st.info("""
### Increase Instagram Budget

Reels campaigns are generating 2.4x better engagement.

**Expected Impact: +14%**
""")

    st.info("""
### Launch Product Bundles

Customers are increasingly purchasing complementary products.

**Expected Impact: +9%**
""")

    st.info("""
### Expand Into Whitefield

Demand growth exceeds competitor activity.

**Expected Impact: +11%**
""")

    st.markdown("---")

    # WHY IS THIS HAPPENING

    st.subheader("Why Is This Happening?")

    explanation_df = pd.DataFrame({
        "Factor": [
            "Search Interest",
            "Customer Behavior",
            "Competitor Activity",
            "Seasonal Factors"
        ],
        "Insight": [
            "↑ 18% increase in local demand",
            "More bundle purchases detected",
            "Lower than regional average",
            "Back-to-work demand increasing"
        ]
    })

    st.dataframe(
        explanation_df,
        use_container_width=True,
        hide_index=True
    )

# =====================================
# RIGHT SIDE
# =====================================

with right:

    # OPPORTUNITY SCORE

    st.subheader("Opportunity Score")

    st.metric(
        "Growth Opportunity",
        "92",
        "+12"
    )

    st.success(
        "Strong Growth Opportunity\n\nMultiple positive signals detected."
    )

    st.markdown("---")

    # RISK ALERTS

    st.subheader("Risk Alerts")

    st.warning("""
**Pricing Pressure**

Competitors reduced pricing by 7%.
""")

    st.warning("""
**Demand Slowdown**

Apparel demand declined 11%.
""")

    st.warning("""
**Inventory Risk**

Two product categories are moving slower than expected.
""")

    st.markdown("---")

    # SINCE LAST LOGIN

    st.subheader("Since Last Login")

    st.markdown("""
- Electronics demand increased 14%
- Whitefield added as a new opportunity zone
- Standing desks entered trending products
- Bengaluru overtook Hyderabad in conversion growth
- One previous opportunity has expired
""")

st.markdown("---")

# =====================================
# AI COPILOT SUMMARY
# =====================================

st.subheader("AI Copilot Summary")

st.info("""
TargetWise AI has identified strong momentum in home office and productivity-focused categories.

Priority actions for the next 7 days:

1. Increase short-form video marketing.
2. Launch bundle offers.
3. Test expansion campaigns in Whitefield.
4. Monitor competitor pricing changes.
5. Reduce exposure to slow-moving inventory.
""")