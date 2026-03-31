# UC8 – Modify and Perform Arithmetic Operations

import pandas as pd


def dataframe_modify_arithmetic():
    # Sample DataFrame
    data = {
        "Name": ["Alice", "Bob", "Charlie"],
        "Salary": [50000, 60000, 70000],
        "Bonus": [5000, 6000, 7000]
    }

    df = pd.DataFrame(data)

    print("Original DataFrame:\n", df)

    # Modify existing column (increase salary by 10%)
    df["Salary"] = df["Salary"] * 1.10

    # Add new column (Total Compensation)
    df["Total"] = df["Salary"] + df["Bonus"]

    # Arithmetic operation (tax deduction 10%)
    df["After_Tax"] = df["Total"] * 0.90

    print("\nModified DataFrame:\n", df)


if __name__ == "__main__":
    dataframe_modify_arithmetic()