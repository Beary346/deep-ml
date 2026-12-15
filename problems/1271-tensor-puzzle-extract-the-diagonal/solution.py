import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    # Your code here
    lst = []
    for i in range(len(A)):
        lst.append(A[i][i])
    return lst