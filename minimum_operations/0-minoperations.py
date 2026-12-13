#!/usr/bin/python3
"""Defines minOperations to calculate minimum Copy All / Paste steps."""


def minOperations(n):
    """Return fewest Copy All and Paste operations to get n 'H' chars."""
    if not isinstance(n, int) or n <= 1:
        return 0

    ops = 0
    divisor = 2
    while n > 1:
        while n % divisor == 0:
            ops += divisor
            n //= divisor
        divisor += 1
    return ops
