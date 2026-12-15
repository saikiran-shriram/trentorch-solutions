import numpy as np


def solve(x):
    """Implement ReLU Activation from the mathematical contract in README.md."""
    x = np.asarray(x)
    return np.maximum(0,x)
