import numpy as np

def kl_divergence(p: list, q: list, eps: float = 1e-12) -> float:
    """
    Returns the divergence as a float.
    """
    # Write code here
    p = np.asarray(p)
    mask = p > 0
    q = np.asarray(q)
    q = np.where(q < eps, 1e-12, q)
    p = p[mask]
    q = q[mask]
    return float(np.sum(p * np.log(p / q)))