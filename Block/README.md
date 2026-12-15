# Hill Block Cipher

## Theory

The Hill cipher encodes blocks of letters as vectors of numbers, using `A = 0` through `Z = 25`. For an `n`-letter block, encryption multiplies its vector by an `n`-by-`n` key matrix and reduces every result modulo 26:

```text
C = K * P mod 26
```

Decryption uses the inverse matrix:

```text
P = K_inverse * C mod 26
```

The key matrix is invertible modulo 26 only when its determinant has a modular inverse modulo 26; equivalently, `gcd(det(K), 26) = 1`. If that condition fails, the encoded blocks cannot all be uniquely recovered.

## This implementation

Text is converted to uppercase and spaces are removed. A final incomplete block is padded with `X`; punctuation and non-letters are not supported as message symbols. The decoder expects a valid invertible key matrix and ciphertext whose length is a multiple of the matrix size.

The Hill cipher is a linear transformation and is not secure for modern use. With enough known plaintext, its key matrix can be recovered using linear algebra.

## Files and tests

- `EncodeBlock.py` — Hill cipher encryption
- `DecodeBlock.py` — Hill cipher decryption
- `test_block.py` — tests for known examples and padding

Run the test file from the repository root using the general test command in the top-level README.
