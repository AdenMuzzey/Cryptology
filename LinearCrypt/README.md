# Linear Cryptanalysis

## Theory

Linear cryptanalysis looks for a linear relation among selected plaintext bits, ciphertext bits, and key-dependent intermediate bits. A useful approximation holds more or less often than chance (one half). With enough known plaintext-ciphertext pairs, an attacker tests key guesses and ranks them by how strongly the observed count is biased away from one half.

## This implementation

The attack targets the final round of the project's four-round, 12-bit simplified DES-style cipher. For each possible 8-bit final-round subkey, it reverses that round to recover the preceding state and evaluates the built-in approximation:

```text
parity(plaintext & 0x001) == parity(state_after_three_rounds & 0x28C)
```

Candidates are ranked by the absolute difference between the number of matches and half the sample count. The output is a ranking, not a guarantee of recovery for arbitrary samples. This is an attack on the project's toy cipher, not full 64-bit DES.

## Files and tests

- `LinearCrypt.py` — final-round subkey ranking
- `test_linearcrypt.py` — tests the ranking using the toy cipher's 12-bit input space

Run the test file from the repository root using the general test command in the top-level README.
