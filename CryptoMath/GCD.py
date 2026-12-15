

def gcd(a, b):
    """Return the non-negative greatest common divisor of two integers."""
    a, b = abs(a), abs(b)
    # Euclidean remainder steps preserve the common divisors.
    while b:
        a, b = b, a % b
    return a


def extended_gcd(a, b):
    """Return ``(g, x, y)`` such that ``a*x + b*y == g == gcd(a, b)``."""
    if b == 0:
        return abs(a), (1 if a >= 0 else -1), 0

    # Back-substitute through the Euclidean algorithm for Bézout coefficients.
    g, x1, y1 = extended_gcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def modInverse(n, m):
    """Return the inverse of n modulo m, or -1 when no inverse exists."""
    if not isinstance(m, int) or isinstance(m, bool) or m <= 1:
        raise ValueError("modulus must be an integer greater than 1")
    a, b, x = extended_gcd(n, m)
    if a != 1:
        return -1
    # The Bézout coefficient is the modular inverse when gcd(n, m) is one.
    return b % m

