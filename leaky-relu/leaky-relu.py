import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    x = np.asarray(x, dtype = float).copy()   # 2nd method using mask/masking
    mask  = x<0
    x[mask] *= alpha
    return x
    #return np.maximum(x,alpha*x)
    pass