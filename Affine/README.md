# Affine Cipher

## Theory

The affine cipher treats each symbol as an integer modulo the alphabet size. Encryption applies

```text
C = (a * P + b) mod N
```

where `P` and `C` are the plaintext and ciphertext symbol numbers, `a` is the multiplier, `b` is the offset, and `N` is the alphabet size. Decryption first subtracts the offset and multiplies by the modular inverse of `a`:

```text
P = a_inverse * (C - b) mod N
```

The multiplier must have a modular inverse, which is exactly the condition `gcd(a, N) = 1`. Otherwise, encryption is not a one-to-one mapping and cannot be reversed for every symbol.

## This implementation

The alphabet has 36 symbols: `A` through `Z`, followed by `0` through `9`. Encryption uses the fixed values `a = 5` and `b = 3`, with `N = 36`. It converts input to uppercase and drops characters other than letters and digits.

The cracker tries every valid multiplier and offset, decrypts the letters under each candidate, and scores the resulting letter counts against expected English frequencies with a chi-squared score. This is a statistical guess, so it works best with sufficiently long English text; it is not guaranteed to identify the key for short or non-English samples.

The encryption and decryption functions print and return their result. The cracker returns its best plaintext guess.

## Files and tests

- `affine.py` — encryption
- `decryptAffine.py` — decryption
- `crackerAffine.py` — frequency-based attack
- `test_affine.py` — tests for encryption, decryption, and cracking

Run the test file from the repository root using the general test command in the top-level README.
