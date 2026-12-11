
import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    x = np.asarray(x, dtype=np.float64)
    n = x.size

    mean = np.mean(x)
    diff = mean - mu0

    if n < 2:
        raise ValueError("At least two observations are required")

    # Single pass over the centered values
    ss = np.sum((x - mean) ** 2)

    if ss == 0.0:
        return 0.0 if diff == 0.0 else float(np.copysign(np.inf, diff))

    return float(diff * np.sqrt(n * (n - 1) / ss))
