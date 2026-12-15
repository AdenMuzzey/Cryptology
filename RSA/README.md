# RSA

## Theory

RSA relies on arithmetic modulo a product of two primes. Given distinct primes `p` and `q`, key generation computes `n = p*q` and Euler's totient `phi(n) = (p - 1)*(q - 1)`. It chooses a public exponent `e` coprime to `phi(n)`, then finds the private exponent `d` satisfying `e*d = 1 mod phi(n)`.

For an integer message `m` with `0 <= m < n`, encryption is `c = m^e mod n`. Decryption is `m = c^d mod n`. The relationship between `e` and `d` makes the modular exponentiation reversible for valid RSA parameters.

## This implementation

`generate_keypair` takes the primes and optionally `e`; it does not generate the primes itself. Encryption and decryption operate on one integer at a time, not directly on text or byte strings. This is textbook RSA without padding, included for learning only. It is not secure for real messages or real keys.

## Files and tests

- `EncryptRSA.py` — key construction and encryption
- `DecryptRSA.py` — decryption
- `test_rsa.py` — tests for key values, round trips, and invalid inputs

Run the test file from the repository root using the general test command in the top-level README.
