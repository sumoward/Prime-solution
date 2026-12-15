# Prime Solution

Find all prime numbers **strictly less than** a positive integer. For example,
the primes below 5 are `[2, 3]`; the primes below 6 are `[2, 3, 5]`.

## Install

Clone the repository and use Python 3.10 or later:

```sh
git clone https://github.com/sumoward/Prime-solution.git
cd Prime-solution
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install .
```

## Usage

```console
$ prime-finder 10
[2, 3, 5, 7]
```

`python -m prime_finder 10` is equivalent. Omitting the bound lists primes
below 100. From Python:

```python
from prime_finder import get_primes, get_primes_via_import, prime_solution

prime_solution(10)            # [2, 3, 5, 7]
get_primes(10)                # NumPy array: [2, 3, 5, 7]
get_primes_via_import(10)     # [2, 3, 5, 7]
```

All three functions return primes in ascending order, exclude the bound
itself, and return an empty result for bounds 1 and 2. They raise
`ValueError` for anything other than a positive built-in `int` (including
booleans, strings, and floats).

## Algorithms

- `prime_solution` uses the [sieve of Eratosthenes](https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes)
  with NumPy slice assignments to mark multiples from each prime's square.
- `get_primes` uses a 6k ± 1 wheel: it handles 2 and 3 separately and skips
  their multiples, keeping only about a third as many sieve entries.
- `get_primes_via_import` uses the optional [primesieve](https://pypi.org/project/primesieve/)
  bindings if installed, and otherwise uses the wheel sieve.

The NumPy sieves use O(n log log n) time and O(n) space for a bound of n.
All three APIs materialize their results, so choose a bound that fits your
available memory.

To try the native backend, run `python -m pip install ".[native]"`.
Building the bindings from source requires a C++ compiler and development
headers for your Python version. On Python 3.10 the binding bundles the
C++ library. On Python 3.11 and later, install the primesieve 12.x C++
library and its headers first (on Ubuntu 24.04: `libprimesieve-dev`).
Ubuntu 22.04's packaged primesieve 7.x is too old for that binding.
The CLI and NumPy implementations do not require these native build tools.

## Development

```sh
python -m pip install -r requirements.txt .
python -m pip check
python -m ruff check .
python -m pytest
```

`requirements.txt` pins the development and CI dependencies. The suite
checks exclusive bounds, invalid input, agreement with trial division, and
the command line.

## Documentation

- Wiki seed (to be published to the GitHub wiki): [wiki/Home.md](wiki/Home.md); once published: https://github.com/sumoward/Prime-solution/wiki
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## Licence

MIT — see [LICENSE](LICENSE).
