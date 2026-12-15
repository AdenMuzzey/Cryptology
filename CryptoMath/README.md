# CryptoMath

## Theory and algorithms

This folder collects arithmetic routines used by the other cryptography modules.

- **Greatest common divisor:** The Euclidean algorithm repeatedly replaces `(a, b)` by `(b, a mod b)` until the remainder is zero. The last nonzero value is the GCD. The extended version also returns coefficients `x` and `y` such that `a*x + b*y = gcd(a, b)`.
- **Modular inverse:** If `gcd(a, n) = 1`, the extended Euclidean algorithm gives a coefficient `x` with `a*x = 1 mod n`; that residue is the inverse. If the GCD is not one, no inverse exists.
- **Euler's totient:** `euler_phi(n)` counts the integers from 1 through `n` that are coprime to `n`. The implementation removes each distinct prime factor `p` and applies `result = result * (1 - 1/p)`.
- **Primality and prime generation:** `is_prime` uses trial division, checking possible factors of the form `6k - 1` and `6k + 1` after handling 2 and 3. `random_prime(bits)` repeatedly chooses a candidate in the requested bit range and tests it. It uses Python's ordinary pseudorandom generator, not a cryptographically secure random source.
- **Factorization:** `factor(n, m)` selects one method: mode 1 uses Fermat's difference of squares and is most effective for factors close together; mode 2 uses Pollard rho and GCDs of differences in a modular sequence; mode 3 uses Pollard p-1, which can find a factor when that prime's predecessor has suitably small prime factors; mode 4 uses a basic quadratic sieve, collecting values of `x^2 - n` that factor over a small prime base and combining even exponent patterns to form a square congruence. These searches have fixed bounds and can return `None` when they do not find a factor.
- **Matrix arithmetic:** `matrix_vector_multiply_mod` multiplies a matrix and vector modulo `n`. `matrix_mod_inverse` uses the determinant and adjugate formula. A matrix has an inverse modulo `n` only if its determinant is coprime to `n`.
- **Frequency analysis:** `char_frequency` counts each distinct character. `chi_squared_score` compares observed counts with expected frequencies; a lower score means a closer statistical fit.
- **Random range helper:** `random_below` returns a value in `[0, upper_bound)` using Python's ordinary pseudorandom generator. It is not suitable for generating real cryptographic keys.

Python integers support arbitrary precision, but algorithms such as trial-division primality testing and the bounded educational factorization methods are not designed for large production cryptographic parameters.

## Files and tests

The modules include `GCD.py`, `EulerPhi.py`, `Prime.py`, `Factor.py`, `MatrixModInverse.py`, `Frequency.py`, and `Random.py`. `test_math.py` tests the main routines and factorization modes.

Run the test file from the repository root using the general test command in the top-level README.
