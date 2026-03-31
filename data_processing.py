# UC10 – Perform Data Analysis and EDA

import pandas as pd


def perform_eda():
    # Load dataset
    df = pd.read_csv("data.csv")

    print("Dataset:\n", df)

    # Statistical summary
    print("\nStatistical Summary:\n", df.describe())

    # Mean, Median
    print("\nMean:\n", df.mean(numeric_only=True))
    print("\nMedian:\n", df.median(numeric_only=True))

    # GroupBy operation
    if "Department" in df.columns:
        group_data = df.groupby("Department")["Salary"].mean()
        print("\nAverage Salary by Department:\n", group_data)

    # Value counts (categorical analysis)
    if "Department" in df.columns:
        print("\nDepartment Counts:\n", df["Department"].value_counts())

    # Correlation
    print("\nCorrelation Matrix:\n", df.corr(numeric_only=True))


if __name__ == "__main__":
    perform_eda()