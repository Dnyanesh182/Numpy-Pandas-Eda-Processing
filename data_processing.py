# UC1 – Create and Explore NumPy Arrays

import numpy as np


def create_and_explore_arrays():
    arr_1d = np.array([1, 2, 3, 4, 5])
    arr_2d = np.array([[1, 2, 3], [4, 5, 6]])

    print("1D Array:", arr_1d)
    print("2D Array:\n", arr_2d)

    print("\n1D Properties:", arr_1d.shape, arr_1d.size, arr_1d.ndim, arr_1d.dtype)
    print("2D Properties:", arr_2d.shape, arr_2d.size, arr_2d.ndim, arr_2d.dtype)

    print("\nReshaped:\n", arr_1d.reshape(5, 1))
    print("Flattened:", arr_2d.flatten())


if __name__ == "__main__":
    create_and_explore_arrays()