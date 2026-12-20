#!/usr/bin/python3
"""Module that computes the minimum operations to reach n H characters."""


def minOperations(n):
    """Calculate the fewest number of Copy All and Paste operations
    needed to result in exactly n H characters in the file.

    Args:
        n (int): Target number of H characters.

    Returns:
        int: Minimum number of operations, or 0 if n is impossible to achieve.
    """
    if not isinstance(n, int) or n <= 1:
        return 0

    ops = 0
    factor = 2

    while factor * factor <= n:
        while n % factor == 0:
            ops += factor
            n //= factor
        factor += 1

    if n > 1:
        ops += n

    return ops
