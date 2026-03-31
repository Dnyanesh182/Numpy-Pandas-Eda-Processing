# UC7 – DataFrame Slicing and Filtering

import pandas as pd


def dataframe_slicing_filtering():
    # Sample DataFrame
    data = {
        "Name": ["Alice", "Bob", "Charlie", "David"],
        "Age": [25, 30, 35, 28],
        "Salary": [50000, 60000, 70000, 55000]
    }

    df = pd.DataFrame(data)

    print("Original DataFrame:\n", df)

    # Column selection
    print("\nSelect 'Name' column:\n", df["Name"])

    # Row selection
    print("\nFirst 2 rows:\n", df.head(2))

    # Slicing using iloc
    print("\nUsing iloc (rows 0-2, cols 0-1):\n", df.iloc[0:3, 0:2])

    # Slicing using loc
    print("\nUsing loc (rows 0-2, specific columns):\n", df.loc[0:2, ["Name", "Salary"]])

    # Filtering
    print("\nFilter Age > 28:\n", df[df["Age"] > 28])


if __name__ == "__main__":
    dataframe_slicing_filtering()