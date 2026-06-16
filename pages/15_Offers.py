import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🏷️ Offers")

st.caption(
    "Unlock exclusive cashback, discounts and loyalty rewards through TargetWise partner brands."
)

# ==========================
# HERO SECTION
# ==========================

st.markdown("""
<div style="
background:linear-gradient(135deg,#0F172A,#1E3A8A);
padding:30px;
border-radius:20px;
color:white;
margin-bottom:25px;
">
<h1 style="margin-bottom:10px;">
🔥 Today's Best Offers
</h1>

<p>
Unlock exclusive cashback, discounts and loyalty rewards through
TargetWise partner brands.
</p>
</div>
""", unsafe_allow_html=True)

st.button(
    "Explore All Deals",
    use_container_width=True
)

st.write("")

# ==========================
# OFFER CARDS - ROW 1
# ==========================

col1, col2, col3 = st.columns(3)

with col1:
    st.image("assets/amazon.png", width=100)
    st.markdown("### Amazon")
    st.write("Electronics Mega Sale")
    st.success("Up to 8% Cashback")

with col2:
    st.image("assets/myntra.png", width=100)
    st.markdown("### Myntra")
    st.write("Fashion Week Exclusive")
    st.success("5x Reward Points")

with col3:
    st.image("assets/nykaa.png", width=100)
    st.markdown("### Nykaa")
    st.write("Beauty Festival Deals")
    st.success("Double Cashback")

st.write("")

# ==========================
# OFFER CARDS - ROW 2
# ==========================

col1, col2, col3 = st.columns(3)

with col1:
    st.image("assets/flipkart.png", width=100)
    st.markdown("### Flipkart")
    st.write("Mobile Savings Event")
    st.success("₹500 Bonus Cashback")

with col2:
    st.image("assets/croma.png", width=100)
    st.markdown("### Croma")
    st.write("Smart Gadget Discounts")
    st.success("Up to 15% Off")

with col3:
    st.image("assets/ajio.png", width=100)
    st.markdown("### AJIO")
    st.write("Luxury Fashion Offers")
    st.success("Triple Reward Points")

st.write("")
st.write("")

# ==========================
# SAVINGS CHART
# ==========================

st.subheader("📈 Monthly Savings Potential")

chart_data = pd.DataFrame({
    "Category": [
        "Fashion",
        "Beauty",
        "Electronics",
        "Groceries"
    ],
    "Savings": [
        1200,
        850,
        1800,
        650
    ]
})

fig = px.bar(
    chart_data,
    x="Category",
    y="Savings",
    text="Savings"
)

fig.update_layout(
    height=450,
    showlegend=False
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================
# AI RECOMMENDATIONS
# ==========================

st.subheader("🧠 Recommended For You")

st.info("""
**Amazon Electronics Festival**

Based on your recent spending,
you could save approximately ₹1,800 this month.
""")

st.info("""
**Myntra Premium Rewards**

You're eligible for 5x bonus points
on fashion purchases this week.
""")

st.info("""
**Nykaa Beauty Bonus**

Activate double cashback before Friday
to maximise rewards.
""")