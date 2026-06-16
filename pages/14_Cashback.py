import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Cashback Wallet",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Cashback Wallet")
st.caption(
    "Your earnings, rewards, and withdrawals in one place."
)

# =====================================
# WALLET HERO
# =====================================

st.markdown("""
<div style="
background:linear-gradient(135deg,#1f1f1f,#3a2f1f);
padding:32px;
border-radius:22px;
color:white;
margin-bottom:25px;
">

<p style="margin:0;opacity:0.8;">
Available Balance
</p>

<h1 style="
color:#FFD28D;
font-size:56px;
margin:10px 0;
">
₹1,280
</h1>

<p>
Ready to withdraw anytime
</p>

</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.button(
        "💸 Withdraw",
        use_container_width=True
    )

with col2:
    st.button(
        "➕ Add Cashback",
        use_container_width=True
    )

with col3:
    st.button(
        "📜 View History",
        use_container_width=True
    )

st.write("")

# =====================================
# QUICK STATS
# =====================================

s1, s2, s3, s4 = st.columns(4)

with s1:
    st.metric(
        "Pending Cashback",
        "₹340"
    )

with s2:
    st.metric(
        "Lifetime Earnings",
        "₹8,430"
    )

with s3:
    st.metric(
        "Transactions",
        "67"
    )

with s4:
    st.metric(
        "Reward Tier",
        "Gold 🟡"
    )

st.divider()

# =====================================
# CASHBACK HISTORY
# =====================================

st.subheader("📜 Cashback History")

history_df = pd.DataFrame({
    "Date": [
        "12 Jun",
        "09 Jun",
        "05 Jun"
    ],
    "Brand": [
        "Amazon",
        "Myntra",
        "Nykaa"
    ],
    "Purchase": [
        "₹3,200",
        "₹2,450",
        "₹1,800"
    ],
    "Cashback": [
        "+₹160",
        "+₹120",
        "+₹90"
    ]
})

st.dataframe(
    history_df,
    use_container_width=True,
    hide_index=True
)

st.divider()

# =====================================
# CASHBACK OPPORTUNITIES
# =====================================

st.subheader("🚀 Cashback Opportunities")

offers_df = pd.DataFrame({
    "Partner": [
        "Amazon",
        "Flipkart"
    ],
    "Offer": [
        "Shop via TargetWise",
        "Electronics Festival"
    ],
    "Reward": [
        "Up to 8%",
        "₹500 Bonus"
    ],
    "Status": [
        "Active",
        "Ending Soon"
    ]
})

st.dataframe(
    offers_df,
    use_container_width=True,
    hide_index=True
)

st.divider()

# =====================================
# AI INSIGHTS
# =====================================

st.subheader("🧠 Cashback Insights")

st.info(
    "Amazon purchases generated the highest cashback this month."
)

st.info(
    "You have ₹340 pending approval from recent transactions."
)

st.info(
    "Using TargetWise partner links could increase earnings by 22%."
)

st.info(
    "You're only ₹720 away from the Platinum Reward Tier."
)