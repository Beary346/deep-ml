import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    lst = []
    for i in range(len(a)):
        lst.append(np.sum(a[:][:i+1]))
    return lst
