import numpy as np


def solve(X):
    # TODO: Standardize each column using its mean and standard deviation.
    X = np.asarray(X)
    std = np.std(X, axis=0)
    return np.where(std == 0 ,0 , (X- np.mean(X , axis = 0))/std )
