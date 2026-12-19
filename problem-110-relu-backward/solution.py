import numpy as np


def solve(x):
    """Implement ReLU Backward from the mathematical contract in README.md."""
    x = np.asarray(x)
    return np.asarray(x) >0
