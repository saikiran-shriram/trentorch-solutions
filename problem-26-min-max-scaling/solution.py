import numpy as np


def solve(X):
    # TODO: Scale each column into [0, 1] using its min and max.
    X = np.asarray(X, dtype=float)
    minimum = np.min(X, axis=0)
    maximum = np.max(X, axis=0)
    return (X - minimum) / (maximum - minimum) if maximum - minimum != 0 else 0
