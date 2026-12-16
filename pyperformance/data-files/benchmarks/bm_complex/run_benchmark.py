"""
Benchmark complex number arithmetic with a Taylor series implementation of sin.

The workload is adapted from a microbenchmark in CPython PR #135233.
"""

import pyperf


def mysin(z):
    i, lasts, s, fact, num, sign = 1, 0, z, 1, z, 1
    while s != lasts:
        lasts = s
        i += 2
        fact *= i * (i - 1)
        num *= z * z
        sign *= -1
        s += num / fact * sign
    return s


if __name__ == "__main__":
    runner = pyperf.Runner()
    runner.metadata["description"] = "complex arithmetic benchmark"
    args = runner.parse_args()
    runner.bench_func("complex_sin_1j", mysin, 1j)
    runner.bench_func("complex_sin_1_plus_1j", mysin, 1 + 1j)
