import numpy as np

def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    """Sum values into bins given by indices."""
    # Your code here
    bins = np.arange(n_bins)[:, None]                 # (n_bins, 1)
    mask = bins == indices[None, :]                   # (n_bins, N)
    return (mask * values[None, :]).sum(axis=1)       # (n_bins,)

