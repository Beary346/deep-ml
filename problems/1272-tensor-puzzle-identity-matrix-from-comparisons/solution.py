import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    lst = np.zeros((n,n), dtype=float)
    for i in range(n):
        lst[i][i] = 1.
    return lst
