import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Customer Dashboard",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Smart Shopping Intelligence")
st.caption("Welcome Back • Your Personal Savings & Cashback Hub")

# ==========================
# KPI CARDS
# ==========================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Spending",
        "₹18,420",
        "Past 30 Days"
    )

with col2:
    st.metric(
        "Smart Savings Identified",
        "₹3,780",
        "Price Comparison Engine"
    )

with col3:
    st.metric(
        "Cashback Earned",
        "₹620",
        "Available to Redeem"
    )

with col4:
    st.metric(
        "Offers Available",
        "14",
        "Across Partner Brands"
    )

st.markdown("---")

# ==========================
# SPENDING BREAKDOWN
# ==========================

st.subheader("Your Brand Spending Breakdown")

spending_data = pd.DataFrame({
    "Brand": [
        "Amazon",
        "Myntra",
        "Nykaa",
        "Flipkart"
    ],
    "Share": [
        42,
        28,
        15,
        15
    ]
})

fig = px.pie(
    spending_data,
    values="Share",
    names="Brand",
    hole=0.5
)

fig.update_layout(
    height=450,
    margin=dict(l=20, r=20, t=20, b=20)
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================
# FAVOURITE BRANDS + SAVINGS
# ==========================

left, right = st.columns(2)

with left:

    st.subheader("Favourite Brands")

    st.info("🛒 Amazon\n\n₹7,800 spent")
    st.info("🛍️ Myntra\n\n₹5,200 spent")
    st.info("💄 Nykaa\n\n₹2,900 spent")

with right:

    st.subheader("Price Comparison Insights")

    st.success(
        """
        **Nike Air Max**

        Purchased on Amazon: ₹7,999

        Cheaper on Ajio: ₹7,299

        **Potential Saving: ₹700**
        """
    )

    st.success(
        """
        **Lakme Sunscreen**

        Purchased on Nykaa: ₹599

        Cheaper on Amazon: ₹529

        **Potential Saving: ₹70**
        """
    )

st.markdown("---")

# ==========================
# AI SHOPPING INSIGHTS
# ==========================

st.subheader("AI Shopping Insights")

st.info(
    "YOU SPEND 42% OF YOUR SHOPPING BUDGET ON AMAZON."
)

st.info(
    "MYNTRA CURRENTLY OFFERS BETTER PRICING ON 18% OF YOUR RECENT FASHION PURCHASES."
)

st.info(
    "BEAUTY PRODUCTS ARE CHEAPER ON NYKAA THIS MONTH."
)

st.info(
    "YOU COULD SAVE ₹3,780 PER YEAR BY SWITCHING SELECT PURCHASES."
)

st.markdown("---")

# ==========================
# CASHBACK + REWARDS
# ==========================

left, right = st.columns(2)

with left:

    st.subheader("Available Cashback")

    st.success(
        """
        **10% Cashback**

        Myntra Orders Above ₹2,000
        """
    )

    st.success(
        """
        **5% Cashback**

        Nykaa Beauty Purchases
        """
    )

    st.success(
        """
        **₹200 Bonus Reward**

        Amazon Orders Above ₹5,000
        """
    )

with right:

    st.subheader("Rewards Progress")

    st.markdown("### 🥇 Gold Member")

    st.markdown("## 1,280 Points")

    progress = 1280 / 2000

    st.progress(progress)

    st.caption(
        "720 points until Platinum Member"
    )

st.markdown("---")

# ==========================
# QUICK SUMMARY
# ==========================

st.subheader("Your Snapshot")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Favourite Brand",
        "Amazon"
    )

with col2:
    st.metric(
        "Largest Saving Opportunity",
        "₹700"
    )

with col3:
    st.metric(
        "Reward Tier",
        "Gold"
    )