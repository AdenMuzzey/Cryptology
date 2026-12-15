# Vigenere Cipher

## Theory

The Vigenere cipher applies a different Caesar shift to each plaintext letter. Map letters to numbers `A = 0` through `Z = 25`, and repeat the keyword to match the letters in the message. For each position:

```text
C_i = (P_i + K_i) mod 26
P_i = (C_i - K_i) mod 26
```

The repeating key makes this a polyalphabetic substitution: the same plaintext letter can encrypt to different ciphertext letters depending on the key position.

The cracker estimates the key length using the index of coincidence. It separates ciphertext letters into columns according to each candidate key period and checks whether those columns have English-like letter coincidences. It then treats each column as a Caesar cipher, tests all 26 shifts, and chooses the shift whose decrypted letter frequencies best match English.

## This implementation

Keys must be non-empty ASCII letters. Encryption and decryption preserve the case of ASCII letters, preserve punctuation and other nonletters, and do not advance the key position for those nonletters. The attack defaults to testing key lengths up to 20 and uses English frequency statistics; short text, unusual language, or a key longer than the search limit can lead to failure or an incorrect guess.

## Files and tests

- `EncryptVigenere.py` — encryption
- `DecryptVigenere.py` — decryption
- `CrackerVigenere.py` — key-length and key estimation
- `_common.py` — shared key validation and shift conversion
- `test_vigenere.py` — tests for round trips and key recovery

Run the test file from the repository root using the general test command in the top-level README.
