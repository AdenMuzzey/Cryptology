
from CryptoMath.GCD import gcd


def _validate_n(n):
    """Reject values that cannot be factored as integers."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")
    if n < 2:
        raise ValueError("n must be at least 2")


def _integer_sqrt(n):
    """Return floor(sqrt(n)) using integer Newton iteration."""
    if n < 0:
        raise ValueError("integer square root is undefined for negative values")
    if n < 2:
        return n

    estimate = 1 << ((n.bit_length() + 1) // 2)
    while True:
        # Newton steps converge from above to the integer square root.
        next_estimate = (estimate + n // estimate) // 2
        if next_estimate >= estimate:
            return estimate
        estimate = next_estimate


def _ceil_sqrt(n):
    """Return the smallest integer whose square is at least n."""
    root = _integer_sqrt(n)
    return root if root * root == n else root + 1


def _primes_up_to(limit):
    """Return all primes no greater than limit using the Sieve of Eratosthenes."""
    sieve = [True] * (limit + 1)
    sieve[0:2] = [False, False]
    for candidate in range(2, limit + 1):
        if sieve[candidate]:
            for multiple in range(candidate * candidate, limit + 1, candidate):
                sieve[multiple] = False
    return [candidate for candidate in range(2, limit + 1) if sieve[candidate]]


def _fermat(n):
    """Return a nontrivial factor of n using Fermat's difference of squares.

    Returns None if no factor is found within the search limit.
    """
    if n == 2:
        return None
    if n % 2 == 0:
        return 2

    # Search for a^2 - n = b^2, which yields factors a-b and a+b.
    a = _ceil_sqrt(n)
    for _ in range(100_000):
        difference = a * a - n
        b = _integer_sqrt(difference)
        if b * b == difference:
            factor = a - b
            if 1 < factor < n:
                return factor
        a += 1
    return None


def _pollard_rho(n):
    """Return a nontrivial factor of n using Pollard's rho cycle search."""
    if n == 2:
        return None
    if n % 2 == 0:
        return 2

    for constant in range(1, 21):
        x = y = 2
        divisor = 1
        for _ in range(100_000):
            x = (x * x + constant) % n
            y = (y * y + constant) % n
            y = (y * y + constant) % n
            # A shared factor appears when the two iterates collide modulo it.
            divisor = gcd(abs(x - y), n)
            if divisor != 1:
                break
        if 1 < divisor < n:
            return divisor
    return None


def _pollard_p1(n):
    """Return a factor using Pollard's p-1 method with a stage-one bound."""
    if n == 2:
        return None
    if n % 2 == 0:
        return 2

    bound = 1000
    primes = _primes_up_to(bound)
    for base in (2, 3, 5, 7, 11):
        if base >= n:
            continue
        common_factor = gcd(base, n)
        if 1 < common_factor < n:
            return common_factor

        value = base
        for prime in primes:
            prime_power = prime
            while prime_power <= bound // prime:
                prime_power *= prime
            value = pow(value, prime_power, n)

        factor = gcd(value - 1, n)
        if 1 < factor < n:
            return factor
    return None


def _quadratic_sieve(n):
    """Return a factor using a basic quadratic sieve.

    The implementation gathers smooth values of x**2 - n over a small factor
    base, then combines their parity vectors to find a square congruence.
    Returns None if no factor is found within the search limit.
    """
    if n == 2:
        return None
    if n % 2 == 0:
        return 2

    root = _integer_sqrt(n)
    if root * root == n:
        return root

    factor_base = []
    for prime in _primes_up_to(100):
        if n % prime == 0:
            if prime < n:
                return prime
            continue
        if prime == 2:
            factor_base.append(prime)
        elif pow(n % prime, (prime - 1) // 2, prime) == 1:
            factor_base.append(prime)
    if not factor_base:
        return None

    relations = []
    basis = {}
    first_x = _ceil_sqrt(n)

    for offset in range(100_000):
        # Keep only values that factor completely over the selected base.
        x = first_x + offset
        remaining = x * x - n
        exponents = [0] * len(factor_base)
        for index, prime in enumerate(factor_base):
            while remaining % prime == 0:
                remaining //= prime
                exponents[index] += 1
        if remaining != 1:
            continue

        relation_index = len(relations)
        relations.append((x, exponents))
        parity = 0
        for index, exponent in enumerate(exponents):
            if exponent % 2:
                parity |= 1 << index

        combination = 1 << relation_index
        while parity:
            pivot = parity.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = (parity, combination)
                break
            basis_parity, basis_combination = basis[pivot]
            parity ^= basis_parity
            combination ^= basis_combination
        if parity:
            continue

        # A zero parity vector gives a product of relations whose exponents are even.
        selected = [
            index
            for index in range(len(relations))
            if combination & (1 << index)
        ]
        x_product = 1
        total_exponents = [0] * len(factor_base)
        for index in selected:
            relation_x, relation_exponents = relations[index]
            x_product = (x_product * relation_x) % n
            for prime_index, exponent in enumerate(relation_exponents):
                total_exponents[prime_index] += exponent

        y_product = 1
        for prime, exponent in zip(factor_base, total_exponents):
            y_product = (y_product * pow(prime, exponent // 2, n)) % n

        for difference in (x_product - y_product, x_product + y_product):
            factor = gcd(difference, n)
            if 1 < factor < n:
                return factor
    return None


def factor(n, m):
    """Return a nontrivial factor of n using the selected mode.

    Modes are 1=Fermat, 2=Pollard rho, 3=Pollard p-1, and
    4=quadratic sieve. Returns None if the selected search finds no factor.
    """
    _validate_n(n)
    if not isinstance(m, int) or isinstance(m, bool):
        raise TypeError("m must be an integer mode from 1 to 4")
    if m == 1:
        return _fermat(n)
    if m == 2:
        return _pollard_rho(n)
    if m == 3:
        return _pollard_p1(n)
    if m == 4:
        return _quadratic_sieve(n)
    raise ValueError("m must be a mode from 1 to 4")