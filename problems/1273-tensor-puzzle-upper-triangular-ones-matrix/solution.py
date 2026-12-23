import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    i = np.arange(n)
    tri = i[:, None] < i[None, :]+1
    return tri.astype(float)