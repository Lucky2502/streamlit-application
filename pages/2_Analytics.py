import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# =====================================
# HEADER
# =====================================

st.title("Analytics")
st.caption("Business Performance Overview")

# =====================================
# KPI ROW
# =====================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Customers",
        "1,284",
        "+12%"
    )

with col2:
    st.metric(
        "Revenue",
        "₹4.2L",
        "+8.4%"
    )

with col3:
    st.metric(
        "Conversion Rate",
        "6.8%",
        "+0.9%"
    )

with col4:
    st.metric(
        "Average Order Value",
        "₹1,950",
        "+4%"
    )

st.markdown("---")

# =====================================
# CUSTOMER ANALYTICS
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Customer Analytics")

    customer_growth = pd.DataFrame(
        {
            "Month": [
                "Jan",
                "Feb",
                "Mar",
                "Apr",
                "May",
                "Jun"
            ],
            "Customers": [
                120,
                160,
                210,
                260,
                340,
                420
            ]
        }
    )

    st.line_chart(
        customer_growth.set_index("Month")
    )

    st.dataframe(
        pd.DataFrame(
            {
                "Metric": [
                    "New Customers",
                    "Returning Customers",
                    "Repeat Purchase Rate"
                ],
                "Value": [
                    "324",
                    "961",
                    "38%"
                ]
            }
        ),
        hide_index=True,
        use_container_width=True
    )

with right:

    st.subheader("Top Customer Locations")

    locations = pd.DataFrame(
        {
            "City": [
                "Mumbai",
                "Delhi",
                "Bengaluru",
                "Hyderabad",
                "Pune"
            ],
            "Customers": [
                324,
                289,
                251,
                180,
                162
            ]
        }
    )

    st.dataframe(
        locations,
        hide_index=True,
        use_container_width=True
    )

st.markdown("---")

# =====================================
# REVENUE + DEMAND
# =====================================

left, right = st.columns(2)

with left:

    st.subheader("Revenue Trends")

    revenue = pd.DataFrame(
        {
            "Month": [
                "Jan",
                "Feb",
                "Mar",
                "Apr",
                "May",
                "Jun"
            ],
            "Revenue": [
                120000,
                145000,
                180000,
                220000,
                290000,
                420000
            ]
        }
    )

    st.line_chart(
        revenue.set_index("Month")
    )

    st.info(
        """
        Peak Day: Saturday

        Lowest Day: Tuesday

        Monthly Growth: +8.4%
        """
    )

with right:

    st.subheader("Demand Insights")

    demand = pd.DataFrame(
        {
            "Category": [
                "Organic Foods",
                "Home Decor",
                "Fitness Equipment",
                "Electronics"
            ],
            "Trend": [
                "Rising ↑",
                "Rising ↑",
                "Stable →",
                "Declining ↓"
            ]
        }
    )

    st.dataframe(
        demand,
        hide_index=True,
        use_container_width=True
    )

    st.markdown("### Opportunity Gaps")

    st.markdown("""
- Protein Powder — High search, low sales
- Indoor Plants — Strong local demand
- Standing Desks — Emerging trend
""")

st.markdown("---")

# =====================================
# LOCATION INTELLIGENCE SUMMARY
# =====================================

st.subheader("Location Intelligence Summary")

col1, col2, col3 = st.columns(3)

with col1:

    st.success("""
### High Demand Zones

- Koramangala
- Indiranagar
- Banjara Hills
""")

with col2:

    st.info("""
### High Conversion Zones

- Powai
- Jubilee Hills
- HSR Layout
""")

with col3:

    st.warning("""
### Expansion Opportunities

- Whitefield
- Noida Sector 18
- Pune West
""")
