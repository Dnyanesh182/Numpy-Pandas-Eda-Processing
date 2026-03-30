# UC2 – Perform NumPy Mathematical Operations

import numpy as np


def numpy_math_operations():
    arr = np.array([10, 20, 30, 40, 50])

    print("Array:", arr)

    # Arithmetic operations
    print("\nAddition:", arr + 5)
    print("Subtraction:", arr - 5)
    print("Multiplication:", arr * 2)
    print("Division:", arr / 2)

    # Mathematical operations
    print("\nSum:", np.sum(arr))
    print("Mean:", np.mean(arr))
    print("Standard Deviation:", np.std(arr))
    print("Min:", np.min(arr))
    print("Max:", np.max(arr))


if __name__ == "__main__":
    numpy_math_operations()