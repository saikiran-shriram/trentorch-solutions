import numpy as np


def solve(a, b):
    """Implement Cosine Similarity from the mathematical contract in README.md."""
    a = np.asarray(a,float)
    b = np.asarray(b,float)
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))
