# UC3 – Apply NumPy Slicing and Indexing

import numpy as np


def numpy_slicing_indexing():
    arr_1d = np.array([10, 20, 30, 40, 50])
    arr_2d = np.array([[1, 2, 3],
                       [4, 5, 6],
                       [7, 8, 9]])

    print("1D Array:", arr_1d)
    print("2D Array:\n", arr_2d)

    # Indexing
    print("\n1D Indexing (index 2):", arr_1d[2])
    print("2D Indexing (row 1, col 2):", arr_2d[1, 2])

    # Slicing
    print("\n1D Slicing (1:4):", arr_1d[1:4])
    print("2D Slicing (rows 0:2, cols 1:3):\n", arr_2d[0:2, 1:3])

    # Subsetting
    print("\nFirst Row:", arr_2d[0])
    print("Second Column:", arr_2d[:, 1])


if __name__ == "__main__":
    numpy_slicing_indexing()