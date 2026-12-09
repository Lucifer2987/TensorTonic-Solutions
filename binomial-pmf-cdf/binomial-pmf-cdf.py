from math  import comb
def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    if not (0 <= p <= 1):
        raise ValueError("p must be in [0, 1]")
    if not (0 <= k <= n):
        raise ValueError("k must be in [0, n]")

    pmf = comb(n, k) * (p ** k) * ((1 - p) ** (n - k))

    # CDF = sum of PMF from 0 to k
    cdf = sum(comb(n, i) * (p ** i) * ((1 - p) ** (n - i)) for i in range(k + 1))

    return {"pmf": pmf, "cdf": cdf}