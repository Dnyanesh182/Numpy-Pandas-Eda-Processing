# UC4 – Reshape and Split NumPy Arrays

import numpy as np


def numpy_reshape_split():
    arr = np.array([1, 2, 3, 4, 5, 6])

    print("Original Array:", arr)

    # Reshape
    reshaped = arr.reshape(2, 3)
    print("\nReshaped Array (2x3):\n", reshaped)

    # Split into equal parts
    split_arrays = np.split(arr, 3)
    print("\nSplit into 3 equal parts:", split_arrays)

    # Unequal split using array_split
    unequal_split = np.array_split(arr, 4)
    print("\nUnequal Split into 4 parts:", unequal_split)


if __name__ == "__main__":
    numpy_reshape_split()