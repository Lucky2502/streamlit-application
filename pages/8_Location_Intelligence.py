import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# =====================================
# HEADER
# =====================================

st.title("Location Intelligence")
st.caption("Geographic Demand Analysis")

# =====================================
# KPI ROW
# =====================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Top Demand Zone",
        "Gachibowli",
        "92 / 100"
    )

with col2:
    st.metric(
        "High Potential Areas",
        "8"
    )

with col3:
    st.metric(
        "Avg Location Score",
        "84"
    )

with col4:
    st.metric(
        "Growth Regions",
        "5"
    )

st.markdown("---")

# =====================================
# MAIN LAYOUT
# =====================================

left, right = st.columns([2, 1])

# =====================================
# LEFT SIDE
# =====================================

with left:

    st.subheader("Demand Heat Map")

    map_df = pd.DataFrame(
        {
            "lat": [
                17.4401,
                17.4484,
                17.4698
            ],
            "lon": [
                78.3489,
                78.3915,
                78.3616
            ]
        }
    )

    st.map(map_df)

# =====================================
# RIGHT SIDE
# =====================================

with right:

    st.subheader("Top Performing Areas")

    area_df = pd.DataFrame(
        {
            "Area": [
                "Gachibowli",
                "Madhapur",
                "Kondapur",
                "Hitech City"
            ],
            "Score": [
                92,
                88,
                83,
                81
            ]
        }
    )

    st.dataframe(
        area_df,
        hide_index=True,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("AI Location Insights")

    st.info(
        "High demand detected in Gachibowli among 18–30 age groups."
    )

    st.info(
        "Madhapur shows strong search activity but lower conversion."
    )

    st.info(
        "Kondapur has low competitor density with rising demand."
    )

    st.markdown("---")

    st.subheader("Opportunity Zones")

    st.success("""
**Expand Marketing in Kondapur**

Demand growing faster than competition.
""")

    st.success("""
**Launch Local Campaigns**

Strong audience concentration in Gachibowli.
""")

st.markdown("---")

# =====================================
# LOCATION SCORECARD
# =====================================

st.subheader("Location Performance Scorecard")

scorecard_df = pd.DataFrame(
    {
        "Area": [
            "Gachibowli",
            "Madhapur",
            "Kondapur",
            "Hitech City",
            "Jubilee Hills",
            "Whitefield"
        ],
        "Demand Score": [
            92,
            88,
            83,
            81,
            79,
            76
        ],
        "Competition": [
            "Medium",
            "Medium",
            "Low",
            "Medium",
            "High",
            "Low"
        ],
        "Growth Trend": [
            "Rising",
            "Growing",
            "Rising",
            "Stable",
            "Stable",
            "Growing"
        ]
    }
)

st.dataframe(
    scorecard_df,
    hide_index=True,
    use_container_width=True
)

st.markdown("---")

# =====================================
# AI RECOMMENDATIONS
# =====================================

st.subheader("AI Expansion Recommendations")

st.success(
    "Kondapur offers the strongest expansion opportunity due to high growth and lower competition."
)

st.success(
    "Whitefield remains an emerging market with improving demand signals."
)

st.warning(
    "Jubilee Hills demand remains healthy but competitive pressure is increasing."
)

st.info(
    "Focus acquisition campaigns around Gachibowli and Madhapur for maximum ROI."
)