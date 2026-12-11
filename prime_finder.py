"""Generate primes strictly below a positive integer."""

import argparse
from math import isqrt

import numpy as np
from numpy.typing import NDArray


def _validate_bound(bound: int) -> None:
    if type(bound) is not int or bound < 1:
        raise ValueError("The upper bound must be a positive integer.")


def prime_solution(starting_number: int) -> list[int]:
    """Return primes below starting_number using the sieve of Eratosthenes."""
    _validate_bound(starting_number)
    if starting_number <= 2:
        return []

    sieve = np.ones(starting_number, dtype=bool)
    sieve[:2] = False
    for prime in range(2, isqrt(starting_number - 1) + 1):
        if sieve[prime]:
            sieve[prime * prime :: prime] = False
    return np.flatnonzero(sieve).tolist()


def get_primes(n: int) -> NDArray[np.intp]:
    """Return primes below n as a NumPy array using a 6k ± 1 wheel."""
    _validate_bound(n)
    if n <= 3:
        return np.arange(2, n, dtype=np.intp)

    sieve = np.ones(n // 3 + (n % 6 == 2), dtype=bool)
    for i in range(1, (isqrt(n - 1) + 2) // 3):
        if sieve[i]:
            prime = (3 * i + 1) | 1
            sieve[prime * prime // 3 :: 2 * prime] = False
            sieve[prime * (prime - 2 * (i & 1) + 4) // 3 :: 2 * prime] = False
    candidates = (3 * np.flatnonzero(sieve)[1:] + 1) | 1
    return np.concatenate((np.array([2, 3], dtype=np.intp), candidates))


def get_primes_via_import(start_number: int) -> list[int]:
    """Return primes below start_number using primesieve if installed."""
    _validate_bound(start_number)
    if start_number <= 2:
        return []

    try:
        import primesieve
    except ModuleNotFoundError as error:
        if error.name != "primesieve":
            raise
        return get_primes(start_number).tolist()
    return list(primesieve.primes(start_number - 1))


def main() -> None:
    """Print primes below the bound supplied on the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int, nargs="?", default=100, help="exclusive bound (default: 100)")
    args = parser.parse_args()
    try:
        primes = prime_solution(args.bound)
    except ValueError as error:
        parser.error(str(error))
    print(primes)


if __name__ == "__main__":
    main()
