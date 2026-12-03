import numpy as np

def dot_product(a: np.ndarray, b: np.ndarray) -> float:
    """
    Mirrors np.dot(a, b) / torch.dot(a, b) for two 1D vectors:

        a . b = sum_i(a_i * b_i)

    A single scalar, the sum of the elementwise product.
    """
    result = 0
    for i in range(len(a)) :
        result += (a[i] *b[i])
    return result

def l1_norm(x: np.ndarray) -> float:
    """
    The L1 ("Manhattan") norm: sum of absolute values.

        ||x||_1 = sum_i(|x_i|)
    """
    result= 0
    for i in range(len(x)) :
        result += abs(x[i])
    return result


def l2_norm(x: np.ndarray) -> float:
    """
    The L2 ("Euclidean") norm: the vector's straight-line length.

        ||x||_2 = sqrt(sum_i(x_i^2)) = sqrt(x . x)
    """
    result = 0
    for i in range(len(x)) :
        result += np.square(x[i])
    return np.sqrt(result)


def linf_norm(x: np.ndarray) -> float:
    """
    The L-infinity ("max") norm: the single largest magnitude entry.

        ||x||_inf = max_i(|x_i|)
    """
    return max(abs(x))
