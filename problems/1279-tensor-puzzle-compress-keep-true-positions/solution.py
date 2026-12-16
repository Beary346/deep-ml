import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    # Your code here
    zeros = np.zeros(len(g))
    for j, i in enumerate(v[g]):
        zeros[j] = i
    return zeros
