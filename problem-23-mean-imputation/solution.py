import numpy as np


def solve(x):
    """Implement Mean Imputation from the mathematical contract in README.md."""
    x = np.asarray(x).copy()
    mean = np.nanmean(x)
    x[np.isnan(x)] = mean
    return x
