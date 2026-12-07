from Modules.data_loader import upload_data

import streamlit as st
import pandas as pd
import plotly.express as px
from Modules.data_cleaning import analyze_data, clean_data
from Modules.eda import show_eda
from Modules.ai_insights import generate_insights

# ---------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="DataSphere | Business Intelligence",
    page_icon="🌐",
    layout="wide"
)

# ---------------------------------
# 2. CUSTOM CSS
# ---------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #0b1020;
    color: white;
}

[data-testid="stMetric"] {
    background-color: #171f35;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #293653;
}

[data-testid="stSidebar"] {
    background-color: #11182b;
}

h1, h2, h3 {
    color: #ffffff;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------
# 3. SAMPLE BUSINESS DATA
# ---------------------------------

sales_data = pd.DataFrame({
    "Month": [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ],
    "Revenue": [
        12000, 15000, 13500, 18000,
        20000, 22000, 19000, 25000,
        27000, 29000, 31000, 35000
    ],
    "Profit": [
        3000, 4000, 3500, 5000,
        5500, 6000, 5200, 7000,
        7500, 8000, 8500, 10000
    ],
    "Orders": [
        120, 140, 135, 160,
        180, 200, 190, 220,
        240, 260, 280, 310
    ]
})

product_data = pd.DataFrame({
    "Product": [
        "Laptop", "Mobile", "Tablet",
        "Headphones", "Smart Watch"
    ],
    "Revenue": [
        85000, 70000, 45000, 30000, 25000
    ]
})

# ---------------------------------
# 4. SIDEBAR NAVIGATION
# ---------------------------------

st.sidebar.title("🌐 DataSphere")

st.sidebar.caption(
    "AI-Powered Business Intelligence"
)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Sales Analytics",
        "AI Insights",
        "Data Upload",
        "About"
    ]
)

st.sidebar.markdown("---")
st.sidebar.success("System Status: Online")

# ---------------------------------
# 5. DASHBOARD PAGE
# ---------------------------------

if page == "Dashboard":

    st.title("Business Overview")
    st.write(
        "Welcome to your DataSphere analytics dashboard."
    )

    st.markdown("---")

    # Calculate KPIs
    total_revenue = sales_data["Revenue"].sum()
    total_profit = sales_data["Profit"].sum()
    total_orders = sales_data["Orders"].sum()

    # KPI Cards
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue",
        f"₹{total_revenue:,.0f}",
        "+18.5%"
    )

    col2.metric(
        "Total Profit",
        f"₹{total_profit:,.0f}",
        "+12.8%"
    )

    col3.metric(
        "Total Orders",
        f"{total_orders:,}",
        "+15.2%"
    )

    st.markdown("---")

    # Revenue Chart
    st.subheader("Monthly Revenue Trend")

    revenue_chart = px.line(
        sales_data,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Analysis"
    )

    revenue_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#171f35",
        plot_bgcolor="#171f35"
    )

    st.plotly_chart(
        revenue_chart,
        use_container_width=True
    )

    # Product Charts
    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Product Revenue")

        product_chart = px.bar(
            product_data,
            x="Product",
            y="Revenue",
            color="Product",
            title="Revenue by Product"
        )

        product_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="#171f35",
            plot_bgcolor="#171f35"
        )

        st.plotly_chart(
            product_chart,
            use_container_width=True
        )

    with col2:

        st.subheader("Revenue Distribution")

        pie_chart = px.pie(
            product_data,
            names="Product",
            values="Revenue",
            hole=0.45
        )

        pie_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="#171f35",
            plot_bgcolor="#171f35"
        )

        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )

# ---------------------------------
# 6. SALES ANALYTICS PAGE
# ---------------------------------

elif page == "Sales Analytics":

    st.title("Sales Analytics")

    st.write(
        "Explore monthly sales, profit and order performance."
    )

    st.dataframe(
        sales_data,
        use_container_width=True
    )

    st.subheader("Profit Analysis")

    profit_chart = px.bar(
        sales_data,
        x="Month",
        y="Profit",
        title="Monthly Profit"
    )

    profit_chart.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        profit_chart,
        use_container_width=True
    )

# ---------------------------------
# 7. AI INSIGHTS PAGE
# ---------------------------------


elif page == "Data Upload":
    st.title("Data Upload")

    uploaded_df = upload_data()

    if uploaded_df is not None:

        st.divider()

        st.subheader("Data Quality Report")

        report = analyze_data(uploaded_df)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Rows", report["Total Rows"])
            st.metric("Missing Values", report["Missing Values"])

        with col2:
            st.metric("Total Columns", report["Total Columns"])
            st.metric("Duplicate Rows", report["Duplicate Rows"])

        with col3:
            st.metric("Numeric Columns", report["Numeric Columns"])
            st.metric("Text Columns", report["Text Columns"])

        st.subheader("Statistical Summary")

        st.dataframe(
            uploaded_df.describe(include="all"),
            use_container_width=True
        )

        st.divider()

        st.subheader("Data Cleaning") 
        st.divider()

        st.subheader("Data Visualization & EDA")

        show_eda(uploaded_df)
        st.divider()

        st.subheader("AI-Powered Business Insights")

        insights = generate_insights(uploaded_df)

        for insight in insights:
            st.info(insight)

        if st.button("Clean My Dataset"):

            cleaned_df = clean_data(uploaded_df)

            st.success("Dataset cleaned successfully!")

            st.write("Cleaned Dataset Preview")

            st.dataframe(cleaned_df, use_container_width=True)

            st.download_button(
                label="Download Cleaned CSV",
                data=cleaned_df.to_csv(index=False).encode("utf-8"),
                file_name="cleaned_data.csv",
                mime="text/csv"
            )

# ---------------------------------
# 8. ABOUT PAGE
# ---------------------------------

elif page == "About":

    st.title("About DataSphere")

    st.write("""
    DataSphere is an AI-powered Business Intelligence
    platform designed to help businesses understand
    their data and make informed decisions.

    **Core Technologies:**

    - Python
    - Streamlit
    - Pandas
    - Plotly
    - Machine Learning

    **Project Type:** Major Project
    """)
from Modules.data_loader import upload_data