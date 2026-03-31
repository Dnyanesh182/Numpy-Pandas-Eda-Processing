# UC9 – Handle Missing and Duplicate Data

import pandas as pd
import numpy as np


def handle_missing_duplicates():
    # Sample DataFrame with missing and duplicate values
    data = {
        "Name": ["Alice", "Bob", "Charlie", "Bob", None],
        "Age": [25, 30, np.nan, 30, 28],
        "Salary": [50000, 60000, 70000, 60000, None]
    }

    df = pd.DataFrame(data)

    print("Original DataFrame:\n", df)

    # Detect missing values
    print("\nMissing Values:\n", df.isnull())

    # Fill missing values
    df["Age"].fillna(df["Age"].mean(), inplace=True)
    df["Salary"].fillna(df["Salary"].median(), inplace=True)
    df["Name"].fillna("Unknown", inplace=True)

    # Remove duplicate rows
    df = df.drop_duplicates()

    print("\nCleaned DataFrame:\n", df)


if __name__ == "__main__":
    handle_missing_duplicates()