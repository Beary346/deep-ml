import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    lst = np.zeros((n,n), dtype=float)
    for i in range(n):
        lst[i][i:] = 1.0
    return lst