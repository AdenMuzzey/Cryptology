
def euler_phi(n):
    """Return the count of integers from 1 through n that are coprime to n."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")
    if n < 1:
        raise ValueError("Input must be a positive integer.")
    
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            # Apply each distinct prime factor only once to the totient.
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    if n > 1:
        result -= result // n
    return result