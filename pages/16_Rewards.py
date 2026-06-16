import streamlit as st
import random

st.title("🎁 Rewards")

# ==========================
# HERO SECTION
# ==========================

st.markdown("""
<div style="
background:linear-gradient(135deg,#7C3AED,#EC4899);
padding:40px;
border-radius:24px;
color:white;
margin-bottom:25px;
">
<h1>Your Rewards Wallet</h1>

<h1 style="
font-size:56px;
margin-top:10px;
margin-bottom:10px;
">
12,480 Points
</h1>

<div style="
display:inline-block;
background:rgba(255,255,255,0.2);
padding:8px 18px;
border-radius:30px;
">
⭐ Gold Member
</div>

<p style="margin-top:20px;">
2,520 points away from Platinum
</p>
</div>
""", unsafe_allow_html=True)

st.progress(0.72)

st.write("")

# ==========================
# REDEEMABLE REWARDS
# ==========================

st.subheader("🎟️ Rewards To Redeem")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🎟️ ₹500 Shopping Voucher")
    st.write("Redeem for any TargetWise partner brand.")
    st.button("Redeem Voucher")

with col2:
    st.markdown("### ☕ Free Coffee Reward")
    st.write("Available at participating cafes.")
    st.button("Redeem Coffee")

with col3:
    st.markdown("### 🎬 Movie Ticket Offer")
    st.write("Get one complimentary ticket.")
    st.button("Redeem Ticket")

st.write("")
st.write("")

# ==========================
# ACHIEVEMENTS
# ==========================

st.subheader("🏆 Achievements")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🛍️ Shopaholic", "50 Purchases")

with col2:
    st.metric("💸 Saver", "₹10,000 Saved")

with col3:
    st.metric("🔥 Streak", "30 Days")

with col4:
    st.metric("👑 Tier", "Gold")

st.write("")
st.write("")

# ==========================
# RECENT ACTIVITY
# ==========================

st.subheader("📜 Recent Reward Activity")

activity = [
    "+450 points earned from Amazon cashback",
    "Redeemed ₹200 voucher",
    "Bonus 300 points from fashion campaign",
    "Gold Tier unlocked"
]

for item in activity:
    st.info(item)

st.write("")
st.write("")

# ==========================
# DAILY LUCKY SPIN
# ==========================

st.markdown("""
<div style="
background:linear-gradient(135deg,#F59E0B,#EF4444);
padding:35px;
border-radius:24px;
color:white;
text-align:center;
">
<h2>🎡 Daily Lucky Spin</h2>

<p>
Spin today and win bonus cashback,
points or exclusive rewards.
</p>
</div>
""", unsafe_allow_html=True)

rewards = [
    "🎉 50 Bonus Points",
    "🎉 100 Bonus Points",
    "🎉 ₹50 Cashback",
    "🎉 ₹100 Cashback",
    "🎉 Double Reward Points",
    "🎉 Free Coffee Reward"
]

if st.button(
    "SPIN NOW",
    use_container_width=True
):
    result = random.choice(rewards)

    st.success(
        f"You won: {result}"
    )