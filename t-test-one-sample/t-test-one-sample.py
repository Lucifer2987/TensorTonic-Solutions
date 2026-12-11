
import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    n = len(x)
    mean = np.mean(x)
    diff = mean - mu0

    ss = np.sum((x - mean) ** 2)

    if ss == 0:
        return 0.0 if diff == 0 else float(np.copysign(np.inf, diff))

    return float(diff * np.sqrt(n * (n - 1) / ss))
