# UC5 – Create Pandas Series and DataFrames

import pandas as pd
import numpy as np


def create_series_dataframes():
    # Series from list
    series_list = pd.Series([10, 20, 30, 40])
    print("Series from List:\n", series_list)

    # Series from NumPy array
    np_array = np.array([1, 2, 3, 4])
    series_np = pd.Series(np_array)
    print("\nSeries from NumPy Array:\n", series_np)

    # DataFrame from dictionary
    data_dict = {
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35]
    }
    df_dict = pd.DataFrame(data_dict)
    print("\nDataFrame from Dictionary:\n", df_dict)

    # DataFrame from list of lists
    data_list = [["John", 28], ["Emma", 24], ["Liam", 32]]
    df_list = pd.DataFrame(data_list, columns=["Name", "Age"])
    print("\nDataFrame from List:\n", df_list)


if __name__ == "__main__":
    create_series_dataframes()