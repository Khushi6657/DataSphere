
import streamlit as st
import pandas as pd
import plotly.express as px


def show_eda(df):

    st.subheader("Exploratory Data Analysis")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    st.write("### Dataset Overview")

    st.write(f"Total Records: {len(df)}")
    st.write(f"Numeric Columns: {len(numeric_columns)}")
    st.write(f"Categorical Columns: {len(categorical_columns)}")

    if numeric_columns:

        st.write("### Numerical Distribution")

        selected_column = st.selectbox(
            "Select a numerical column",
            numeric_columns
        )

        fig = px.histogram(
            df,
            x=selected_column,
            title=f"Distribution of {selected_column}"
        )

        st.plotly_chart(fig, use_container_width=True)

    if categorical_columns:

        st.write("### Category Analysis")

        selected_category = st.selectbox(
            "Select a categorical column",
            categorical_columns
        )

        category_counts = (
            df[selected_category]
            .value_counts()
            .reset_index()
        )

        category_counts.columns = [
            selected_category,
            "Count"
        ]

        fig = px.bar(
            category_counts,
            x=selected_category,
            y="Count",
            title=f"Count by {selected_category}"
        )

        st.plotly_chart(fig, use_container_width=True)
