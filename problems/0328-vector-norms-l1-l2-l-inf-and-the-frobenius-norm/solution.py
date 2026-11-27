import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:

    c = 0

    if norm_type == "l1":
        c = float(np.sum(np.abs(arr)))

    elif norm_type == "l2":
        c = float(np.sqrt(np.sum(arr**2)))

    elif norm_type == "linf":
        c = float(np.max(np.abs(arr)))

    elif norm_type == "frobenius":
        if arr.ndim != 2:
            raise ValueError("Frobenius requires a 2D matrix")
        else:
            c = float(np.sqrt(np.sum(arr**2)))

    else:
        raise ValueError("Invalid norm type")

    return c