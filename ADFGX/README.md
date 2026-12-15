# ADFGX Cipher

## Theory

The classical ADFGX cipher combines two transformations. First, a keyed 5-by-5 Polybius square maps each plaintext letter to a pair of coordinate symbols chosen from `A`, `D`, `F`, `G`, and `X`. The square has 25 cells, so `I` and `J` share a cell. Second, a columnar transposition rearranges the coordinate stream according to a keyword. Decryption reverses the transposition and then maps each coordinate pair back through the square.

The keyed square changes the letter-to-coordinate mapping; the transposition changes the order of the coordinates. Both stages are needed for the complete classical ADFGX cipher.

## This implementation

The code creates the keyed square and implements only the coordinate substitution and its inverse. It does **not** implement the columnar transposition stage, so its output is the intermediate coordinate text rather than a complete classical ADFGX ciphertext. Encryption removes spaces, converts to uppercase, maps `J` to `I`, and ignores characters not in the square. Decryption requires an even-length string of valid coordinate symbols.

## Files and tests

- `EncryptADFGX.py` — keyed square and plaintext-to-coordinate mapping
- `DecryptADFGX.py` — inverse coordinate mapping
- `test_adfgx.py` — tests for mapping, normalization, and invalid coordinate input

Run the test file from the repository root using the general test command in the top-level README.
