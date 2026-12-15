# Differential Cryptanalysis

## Theory

Differential cryptanalysis studies how differences between related plaintexts propagate through a cipher. For a Feistel cipher, a chosen pair of plaintexts with a controlled difference can produce a predictable relationship between the differences in later halves. An attacker can test candidate subkeys by partially undoing the last round and checking whether the observed differences agree with the round function for that candidate. The correct key is expected to receive more matches than incorrect guesses.

## This implementation

The attack targets the third round of the project's 12-bit, three-round simplified DES-style cipher. It accepts chosen plaintext pairs that share the same initial right half, together with the corresponding ciphertext pairs. For each possible 8-bit third-round subkey, it checks the derived differential relationship and ranks candidates by match count.

The result is a ranking, not a general guarantee of key recovery. Its usefulness depends on the chosen pairs and on this specific toy cipher; it is not an attack implementation for standard 64-bit DES.

## Files and tests

- `DifferentailCrypt.py` — third-round subkey ranking
- `test_differentialcrypt.py` — tests using chosen pairs from the toy cipher

Run the test file from the repository root using the general test command in the top-level README.
