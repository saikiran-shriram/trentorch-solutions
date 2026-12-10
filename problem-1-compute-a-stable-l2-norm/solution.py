import numpy as np


def solve(x):
    """Implement Compute a Stable L2 Norm from the mathematical contract in README.md."""
    x = np.asarray(x)
    scale = np.max(np.abs(x))
    if scale == 0:
        return 0.0
    return scale*np.linalg.norm(x/scale)
