import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    # Your code here
    rws = np.arange(len(A))
    return np.array([A[i][i] for i in rws], dtype=float)
