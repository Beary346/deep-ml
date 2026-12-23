import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    nums = np.arange(n)
    mask = nums[:, None] == nums[None, :]
    return mask.astype(float)
