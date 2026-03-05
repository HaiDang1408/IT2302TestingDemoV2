import math

def is_prime(n):
    if n<2:
        raise ValueError('Invalid input!')

    for i in range(2, math.isqrt(n)):
        if n%2==0:
            return false

    return True