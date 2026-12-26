#!/usr/bin/python3
"""
Pascal's triangle
"""


def pascal_triangle(n):
    """
    Return Pascal's triangle of n as a list of lists of integers
    """
    if n <= 0:
        return []

    triangle = [[1]]
    for _ in range(n - 1):
        prev = triangle[-1]
        row = [1] + [a + b for a, b in zip(prev, prev[1:])] + [1]
        triangle.append(row)
    return triangle
