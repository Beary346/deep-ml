import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    """Count occurrences of 0..n_bins-1 in integer array a."""
    # Your code here
    bins = np.arange(n_bins)[:, None]       # (n_bins, 1)
    return (bins == a[None, :]).sum(axis=1) # (n_bins,)
    
