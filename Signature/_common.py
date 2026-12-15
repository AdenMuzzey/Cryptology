import hashlib

from CryptoMath.Prime import is_prime, random_prime
from CryptoMath.Random import random_below


_PRIME_BITS = 16


def _is_integer(value):
    """Return whether value is an integer but not a boolean."""
    return isinstance(value, int) and not isinstance(value, bool)


def _message_digest(message):
    """Hash supported message values with SHA-256 and return the digest as an integer."""
    if isinstance(message, str):
        message = message.encode("utf-8")
    elif isinstance(message, int) and not isinstance(message, bool):
        if message < 0:
            raise ValueError("integer messages must be non-negative")
        message = message.to_bytes(max(1, (message.bit_length() + 7) // 8), "big")
    elif isinstance(message, bytearray):
        message = bytes(message)
    elif not isinstance(message, bytes):
        raise TypeError("message must be a string, bytes, or non-negative integer")
    return int.from_bytes(hashlib.sha256(message).digest(), "big")


def _random_below(upper_bound):
    """Get a pseudorandom value from the shared CryptoMath random helper."""
    return random_below(upper_bound)


def _random_prime(bits):
    """Get a pseudorandom prime from the CryptoMath prime helper."""
    return random_prime(bits)


def _safe_prime_group():
    """Build a small safe-prime group with generators of orders q and 2q."""
    while True:
        subgroup_order = _random_prime(_PRIME_BITS - 1)
        modulus = 2 * subgroup_order + 1
        if not is_prime(modulus):
            continue

        for _ in range(100):
            candidate = _random_below(modulus - 3) + 2
            # Safe-prime factorization p-1=2q makes these order checks sufficient.
            if (
                pow(candidate, 2, modulus) != 1
                and pow(candidate, subgroup_order, modulus) != 1
            ):
                full_generator = candidate
                subgroup_generator = pow(candidate, 2, modulus)
                return (
                    modulus,
                    subgroup_order,
                    full_generator,
                    subgroup_generator,
                )
