from EncryptRSA import _validate_integer, _validate_key


def decrypt(ciphertext, private_key):
    """Decrypt one integer ciphertext with a private ``(d, n)`` key."""
    _validate_integer(ciphertext, "ciphertext")
    exponent, modulus = _validate_key(private_key, "private_key")
    if not 0 <= ciphertext < modulus:
        raise ValueError("ciphertext must satisfy 0 <= ciphertext < modulus")
    # RSA decryption applies the private exponent modulo the same modulus.
    return pow(ciphertext, exponent, modulus)