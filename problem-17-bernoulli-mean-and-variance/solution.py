import numpy as np


def solve(x):
    """Implement Bernoulli Mean and Variance from the mathematical contract in README.md."""
    x = np.asarray(x)
    if x.ndim != 1 or x.size == 0 or not np.all((x == 0) | (x == 1)):
        raise ValueError()
    p = np.mean(x)
    var = p*(1-p)
    return p,var
