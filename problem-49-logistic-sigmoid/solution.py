import numpy as np

def solve(x):
    """Implement Logistic Sigmoid from the mathematical contract in README.md."""
    x = np.asarray(x)
    if np.where(x >= 0) :
        return 1/(1+np.exp(-x))
    else :
        return np.exp(x) / (1+ np.exp(x))
