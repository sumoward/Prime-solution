"""Test for the prime finder function."""

import subprocess
import sys
from math import isqrt
from types import SimpleNamespace

import pytest

from prime_finder import get_primes, get_primes_via_import, prime_solution


def test_prime_solution():
    """A test of the solution to the prime conundrum.

    Output:
    A list of all prime numbers which are smaller than the input-number.
    E.g.
      If input is 5
        Output is: 2, 3
      If input is 6
        Output is: 2, 3, 5
    """
    with pytest.raises(ValueError):
        prime_solution("Iamastring")
    with pytest.raises(ValueError):
        prime_solution(-1)

    assert prime_solution(1) == []
    assert prime_solution(2) == []
    assert prime_solution(3) == [2]
    assert prime_solution(5) == [2, 3]
    assert prime_solution(6) == [2, 3, 5]
    assert prime_solution(29) == [2, 3, 5, 7, 11, 13, 17, 19, 23]
    assert prime_solution(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert prime_solution(300000)[-1] == 299993


@pytest.mark.parametrize("finder", [prime_solution, get_primes, get_primes_via_import])
@pytest.mark.parametrize("bound", [0, -1, True, 5.0, "5", None])
def test_invalid_bounds(finder, bound):
    with pytest.raises(ValueError, match="positive integer"):
        finder(bound)


@pytest.mark.parametrize("finder", [prime_solution, get_primes, get_primes_via_import])
def test_exclusive_bounds_against_trial_division(finder, monkeypatch):
    monkeypatch.setitem(sys.modules, "primesieve", None)
    for bound in range(1, 250):
        expected = [
            n for n in range(2, bound) if all(n % d for d in range(2, isqrt(n) + 1))
        ]
        assert list(finder(bound)) == expected, f"upper bound: {bound}"


def test_optional_backend_uses_inclusive_endpoint(monkeypatch):
    def primes(inclusive_bound):
        assert inclusive_bound == 6
        return [2, 3, 5]

    monkeypatch.setitem(sys.modules, "primesieve", SimpleNamespace(primes=primes))
    assert get_primes_via_import(7) == [2, 3, 5]


def test_installed_native_backend():
    pytest.importorskip("primesieve")
    for bound in (1, 2, 3, 7, 30, 250):
        assert get_primes_via_import(bound) == prime_solution(bound)


@pytest.mark.parametrize(
    ("bound", "code", "output"),
    [("7", 0, "[2, 3, 5]"), ("0", 2, "positive integer"), ("abc", 2, "invalid int value")],
)
def test_cli(bound, code, output):
    result = subprocess.run(
        [sys.executable, "-m", "prime_finder", bound],
        capture_output=True,
        text=True,
    )
    assert result.returncode == code
    if code == 0:
        assert result.stdout.strip() == output
    else:
        assert output in result.stderr
