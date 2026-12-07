

import pandas as pd


def analyze_data(df):

    report = {
        "Total Rows": len(df),
        "Total Columns": len(df.columns),
        "Missing Values": int(df.isnull().sum().sum()),
        "Duplicate Rows": int(df.duplicated().sum()),
        "Numeric Columns": len(df.select_dtypes(include="number").columns),
        "Text Columns": len(df.select_dtypes(include="object").columns)
    }

    return report


def clean_data(df):

    cleaned_df = df.copy()

    # Remove duplicate rows
    cleaned_df = cleaned_df.drop_duplicates()

    # Handle missing values
    for column in cleaned_df.columns:

        if cleaned_df[column].isnull().sum() > 0:

            if pd.api.types.is_numeric_dtype(cleaned_df[column]):

                cleaned_df[column] = cleaned_df[column].fillna(
                    cleaned_df[column].median()
                )

            else:

                cleaned_df[column] = cleaned_df[column].fillna(
                    cleaned_df[column].mode().iloc[0]
                    if not cleaned_df[column].mode().empty
                    else "Unknown"
                )

    return cleaned_df

