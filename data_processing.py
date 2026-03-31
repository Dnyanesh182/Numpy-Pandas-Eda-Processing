# UC6 – Read Data from CSV File

import pandas as pd


def read_csv_file():
    # Read CSV file
    df = pd.read_csv("data.csv")

    # Display data
    print("Dataset:\n", df)

    # Basic info
    print("\nFirst 5 Rows:\n", df.head())
    print("\nShape:", df.shape)
    print("\nColumns:", df.columns)


if __name__ == "__main__":
    read_csv_file()