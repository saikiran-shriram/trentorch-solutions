import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> np.ndarray:
    """
    Apply the logistic sigmoid 1/(1+e^-x) element-wise to an array of logits without
    overflowing for large positive or negative values.

    Returns:
        A float NumPy array of the same shape with values in [0,1].
    """
    x = np.asarray(x, dtype=float)
    mask1 = x >= 0
    mask2 = x < 0
    result1 = 1/(1+np.exp(-x[mask1]))
    result2 = np.exp(x[mask2])/(1+np.exp(x[mask2]))
    ans = np.empty(len(x),dtype=float)
    ans[mask1] = result1
    ans[mask2] = result2
    return ans
