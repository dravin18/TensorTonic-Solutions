import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X)
    N, _ = X.shape
    mu = np.mean(X, axis = 0)
    X = X - mu
    return (X.T@X) / (N -1)