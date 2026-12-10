import numpy as np


def solve(x):
    """Implement Normalize a Vector from the mathematical contract in README.md."""
    x = np.asarray(x)
    if np.all(x == 0) :
        raise ValueError
    return x/np.linalg.norm(x)
