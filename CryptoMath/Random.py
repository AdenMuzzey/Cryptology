from random import randrange


def random_below(upper_bound):
    """Return a pseudorandom integer in the half-open interval [0, upper_bound)."""
    if not isinstance(upper_bound, int) or isinstance(upper_bound, bool):
        raise TypeError("upper_bound must be an integer")
    if upper_bound <= 0:
        raise ValueError("upper_bound must be positive")
    # randrange excludes the upper endpoint.
    return randrange(upper_bound)
