# Cryptology Portfolio

This repository contains implementations and experiments in classical and modern cryptology. The code is organized by topic; each topic folder contains its related source files and, where available, tests.

> **Folder guides:** Each project topic folder has its own README with a theory overview and a description of the implementation's scope and tests.

## About Me

As the name implies, I am Aden Muzzey. I've always have been intrested in cryptology for its puzzle like nature. 

Throughout this process I've understood algorithms talked about in many other classeson a much better level. My favorite was implementing DES, mostly since I was earlier on in the process and not pushing to get it done quickly. 

As of now my attention is focused on watching quantum encryption since it will quickly become the most important version.

## Project Folders

- `ADFGX` — ADFGX cipher
- `Affine` — affine cipher and cryptanalysis
- `Block` — Hill block cipher
- `Blockchain` — a simple blockchain
- `CryptoMath` — number-theory and cryptography helpers
- `Des` — simplified DES-style cipher
- `DifferentialCrypt` — differential cryptanalysis
- `LinearCrypt` — linear cryptanalysis
- `RSA` — RSA encryption and decryption
- `Signature` — RSA, ElGamal, and DSA signatures
- `Vigenere` — Vigenère cipher and cryptanalysis

## Running the Tests

Run a test file from the repository root in a terminal. Use the same general form for any test file, replacing the placeholder with that file's relative path:

```text
python <path-to-test-file>
```

For example, the path should point to a test file inside its topic folder. If using the repository's Windows virtual environment, use its Python executable in place of `python`:

```text
.\.venv\Scripts\python.exe <path-to-test-file>
```

Each test file can be run independently. The project currently uses Python's standard library for its tests and does not require installing third-party packages.

## Optional Selections and Extensions

- **Classical cryptosystems:** ADFGX and a block cipher, implemented as a Hill cipher.
- **DES elective:** Linear cryptanalysis of the simplified DES-style cipher in this project. This attack is for the project's small teaching cipher, not full 64-bit DES.
- **Cryptomath option:** Modular matrix inversion.
- **Factoring extension:** The factorization module includes the quadratic sieve in addition to Fermat, Pollard rho, and Pollard p-1 methods.
- **Additional topics:** Blockchain and digital signatures. The signature implementations include RSA, ElGamal, and DSA; the ElGamal implementation is a signature scheme, not ElGamal encryption.
