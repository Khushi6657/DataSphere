
import pandas as pd


def generate_insights(df):

    insights = []

    # Check whether the dataset is empty
    if df.empty:
        return ["The uploaded dataset is empty."]

    # Identify numerical columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    # Identify categorical columns
    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    # Generate numerical insights
    for column in numeric_columns:

        average = df[column].mean()
        maximum = df[column].max()
        minimum = df[column].min()

        insights.append(
            f"Average {column}: {average:.2f}"
        )

        insights.append(
            f"Highest {column}: {maximum}"
        )

        insights.append(
            f"Lowest {column}: {minimum}"
        )

    # Generate category insights
    for column in categorical_columns:

        if not df[column].dropna().empty:

            top_category = (
                df[column].value_counts().idxmax()
            )

            insights.append(
                f"Most common {column}: {top_category}"
            )

    return insights
