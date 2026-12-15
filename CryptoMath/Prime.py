
from CryptoMath.Random import random_below


def is_prime(n):
    """Return whether n is prime using trial division by 6k ± 1 candidates."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    # Every remaining prime is congruent to 1 or 5 modulo 6.
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def random_prime(bits):
    """Return a pseudorandom prime with exactly the requested bit length."""
    if not isinstance(bits, int) or isinstance(bits, bool):
        raise TypeError("bits must be an integer")
    if bits < 2:
        raise ValueError("bits must be at least 2")

    while True:
        lower_bound = 1 << (bits - 1)
        candidate = lower_bound + random_below(lower_bound)
        if bits > 2:
            candidate |= 1
        # Reject candidates until the requested bit length is prime.
        if is_prime(candidate):
            return candidate   
    