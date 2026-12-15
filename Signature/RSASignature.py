
from CryptoMath.GCD import gcd, modInverse

from Signature._common import _is_integer, _message_digest, _random_prime


def RSA_signature(message):
    """Return a textbook RSA signature packet for a message.

    Fresh 16-bit primes are used to keep this educational implementation
    tractable with the repository's trial-division primality test.
    """
    message_hash = _message_digest(message)
    exponent = 65537

    while True:
        p = _random_prime(16)
        q = _random_prime(16)
        if p == q:
            continue
        modulus = p * q
        totient = (p - 1) * (q - 1)
        if gcd(exponent, totient) == 1:
            break

    private_exponent = modInverse(exponent, totient)
    # Sign the digest as an integer modulo the RSA modulus.
    signature = pow(message_hash % modulus, private_exponent, modulus)
    return {
        "algorithm": "RSA",
        "message": message,
        "signature": signature,
        "public_key": {"e": exponent, "n": modulus},
    }


def verify_RSA(packet):
    """Verify an RSA signature packet; return False for invalid packets."""
    if not isinstance(packet, dict) or packet.get("algorithm") != "RSA":
        return False

    message = packet.get("message")
    signature = packet.get("signature")
    public_key = packet.get("public_key")
    if (
        not _is_integer(signature)
        or not isinstance(public_key, dict)
        or not _is_integer(public_key.get("e"))
        or not _is_integer(public_key.get("n"))
    ):
        return False

    exponent, modulus = public_key["e"], public_key["n"]
    if exponent <= 0 or modulus <= 1 or not 0 <= signature < modulus:
        return False
    try:
        message_hash = _message_digest(message)
    except (TypeError, ValueError):
        return False
    # A valid signature reproduces the reduced message digest.
    return pow(signature, exponent, modulus) == message_hash % modulus