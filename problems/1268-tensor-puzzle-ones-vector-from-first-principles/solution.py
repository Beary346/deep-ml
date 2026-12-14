import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    # Your code here
    arr = np.arange(n)
    return list(map(lambda a: 1, arr))
