from CryptoMath.GCD import gcd, modInverse
from CryptoMath.Prime import is_prime


def _validate_integer(value, name):
    """Reject bools and other non-integer values for RSA operations."""
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{name} must be an integer")


def _validate_key(key, name):
    """Return a validated (exponent, modulus) key pair."""
    if not isinstance(key, (tuple, list)) or len(key) != 2:
        raise ValueError(f"{name} must be a (exponent, modulus) pair")

    exponent, modulus = key
    _validate_integer(exponent, f"{name} exponent")
    _validate_integer(modulus, f"{name} modulus")
    if exponent <= 0 or modulus <= 1:
        raise ValueError(f"{name} exponent and modulus must be positive")
    return exponent, modulus


def generate_keypair(p, q, e=65537):
    """Create textbook RSA public and private keys from distinct primes.

    Returns ``((e, n), (d, n))``. This implementation is for learning and
    does not add a secure padding scheme.
    """
    _validate_integer(p, "p")
    _validate_integer(q, "q")
    _validate_integer(e, "e")
    if p == q or not is_prime(p) or not is_prime(q):
        raise ValueError("p and q must be distinct prime numbers")

    modulus = p * q
    totient = (p - 1) * (q - 1)
    if not 1 < e < totient:
        raise ValueError("e must be greater than 1 and less than the totient")
    if gcd(e, totient) != 1:
        raise ValueError("e must be coprime to the totient")

    # The modular inverse satisfies e*d ≡ 1 (mod φ(n)).
    private_exponent = modInverse(e, totient)
    if private_exponent == -1:
        raise ArithmeticError("could not calculate the private exponent")

    return (e, modulus), (private_exponent, modulus)


def encrypt(message, public_key):
    """Encrypt one integer message with a public ``(e, n)`` key."""
    _validate_integer(message, "message")
    exponent, modulus = _validate_key(public_key, "public_key")
    if not 0 <= message < modulus:
        raise ValueError("message must satisfy 0 <= message < modulus")
    # Three-argument pow performs modular exponentiation without huge intermediates.
    return pow(message, exponent, modulus)