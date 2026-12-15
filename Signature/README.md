# Digital Signatures

## Shared idea

A digital signature lets a signer use a private key to create a value tied to a message. A verifier uses the corresponding public key and the message to check the signature. These implementations hash messages with SHA-256. Each returned packet includes the message, signature, algorithm name, and public verification parameters.

The public key included in a packet is not proof of who created it. A verifier must obtain or authenticate the public key through a trusted channel. These implementations use small educational parameters and Python's ordinary pseudorandom generator; they are demonstrations, not secure signature systems.

## Algorithms implemented

### RSA signature

RSA signing raises the reduced message digest to the private exponent modulo `n`. Verification raises the signature to the public exponent and checks that the result equals the digest reduced modulo `n`. The implementation uses fresh 16-bit primes and no secure encoding or padding, so it is intentionally insecure.

### ElGamal signature

ElGamal signatures use a multiplicative group modulo a prime `p`. A private key `x` gives public key `y = g^x mod p`. For a per-signature nonce `k` coprime to `p - 1`, the signer computes `r = g^k mod p` and `s = k_inverse * (H(message) - x*r) mod (p - 1)`. Verification checks `g^H = y^r * r^s mod p`. This is the ElGamal **signature** algorithm; the folder does not implement ElGamal encryption.

### DSA signature

DSA uses a subgroup of order `q` modulo `p`. With private key `x` and public key `y = g^x mod p`, the signer chooses a nonce `k` and computes `r = (g^k mod p) mod q` and `s = k_inverse * (H(message) + x*r) mod q`. Verification recomputes a subgroup value from the digest, signature, and public key and accepts when it equals `r`.

## Files and tests

- `RSASignature.py` — RSA signing and verification
- `ElgamalSignature.py` — ElGamal signing and verification
- `DSASignature.py` — DSA signing and verification
- `_common.py` — message hashing and educational key/group generation
- `test_signature.py` — signing, verification, and tampering tests

Run the test file from the repository root using the general test command in the top-level README.
