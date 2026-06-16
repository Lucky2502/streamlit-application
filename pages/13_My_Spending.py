import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="My Spending",
    page_icon="💳",
    layout="wide"
)

st.title("💳 My Spending Intelligence")
st.caption("AI-powered breakdown of your shopping behavior")

# ==========================
# PREMIUM SPENDING CARD
# ==========================

st.markdown("""
<div style="
background:#0F172A;
padding:30px;
border-radius:24px;
color:white;
border:1px solid #C9A86A;
margin-bottom:25px;
">

<div style="
display:flex;
justify-content:space-between;
font-size:14px;
margin-bottom:20px;
">
<span>TARGETWISE</span>
<span>TW BANK</span>
</div>

<h3 style="margin-bottom:8px;">
Monthly Spending
</h3>

<h1 style="
font-size:52px;
margin-bottom:10px;
font-family:Playfair Display;
">
₹24,580
</h1>

<p>
32% of your spending limit used
</p>

</div>
""", unsafe_allow_html=True)

# ==========================
# SPENDING HEALTH SCORE
# ==========================

st.success(
    "🏆 Spending Health Score: 86 / 100 • Excellent Spending Control"
)

# ==========================
# KPI ROW
# ==========================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Monthly Spend",
        "₹24,580"
    )

with col2:
    st.metric(
        "Potential Savings",
        "₹1,740"
    )

with col3:
    st.metric(
        "Top Category",
        "Fashion"
    )

with col4:
    st.metric(
        "Top Brand",
        "Amazon"
    )

# ==========================
# MONTHLY TREND
# ==========================

st.subheader("📈 Monthly Spending Trend")

trend_df = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Spend": [14000, 16000, 18000, 19000, 22000, 24580]
})

trend_fig = px.line(
    trend_df,
    x="Month",
    y="Spend",
    markers=True
)

st.plotly_chart(
    trend_fig,
    use_container_width=True
)

# ==========================
# BRAND BREAKDOWN
# ==========================

left, right = st.columns([1, 1])

with left:

    st.subheader("📊 Brand Spending Breakdown")

    pie_df = pd.DataFrame({
        "Brand": [
            "Amazon",
            "Myntra",
            "Nykaa",
            "Flipkart"
        ],
        "Amount": [
            10200,
            6100,
            4200,
            4080
        ]
    })

    pie_fig = px.pie(
        pie_df,
        names="Brand",
        values="Amount",
        hole=0.55
    )

    st.plotly_chart(
        pie_fig,
        use_container_width=True
    )

with right:

    st.subheader("🏪 Spending by Brand")

    brand_df = pd.DataFrame({
        "Brand": [
            "Amazon",
            "Myntra",
            "Nykaa",
            "Flipkart"
        ],
        "Amount": [
            "₹10,200",
            "₹6,100",
            "₹4,200",
            "₹4,080"
        ],
        "Share": [
            "42%",
            "25%",
            "18%",
            "15%"
        ]
    })

    st.dataframe(
        brand_df,
        use_container_width=True,
        hide_index=True
    )

# ==========================
# AI SAVINGS OPPORTUNITIES
# ==========================

st.subheader("🧠 AI Savings Opportunities")

st.info("""
**Beauty Category**

Switch to partner offers → Save ₹520/month
""")

st.info("""
**Electronics**

Flipkart offers lower pricing → 12% cheaper
""")

st.info("""
**Fashion**

Use TargetWise partners → ₹350 cashback available
""")

st.info("""
**Groceries**

BigBasket vs Blinkit optimization → Save ₹280/month
""")

# ==========================
# AI INSIGHTS
# ==========================

st.subheader("✨ Spending Intelligence")

st.markdown("""
🔹 Amazon accounts for 42% of your monthly spending.

🔹 Fashion is your highest-spending category.

🔹 You are spending 18% more than last month.

🔹 Potential annual savings identified: ₹20,880.

🔹 Cashback optimisation could increase rewards earnings by 27%.
""")