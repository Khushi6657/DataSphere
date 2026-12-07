
import streamlit as st
import pandas as pd


def upload_data():

    st.subheader("Upload Your Business Data")

    uploaded_file = st.file_uploader(
        "Choose a CSV or Excel file",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:

        try:
            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)

            else:
                df = pd.read_excel(uploaded_file)

            st.success("File uploaded successfully!")

            st.subheader("Data Preview")
            st.dataframe(df.head(10), use_container_width=True)

            st.subheader("Dataset Information")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Total Rows", df.shape[0])

            with col2:
                st.metric("Total Columns", df.shape[1])

            with col3:
                st.metric("Missing Values", int(df.isnull().sum().sum()))

            return df

        except Exception as e:
            st.error(f"Unable to read file: {e}")

    return None
