#!/usr/bin/python3
"""Module that calculates how many square units of rainwater are retained."""


def rain(walls):
    """Calculate total square units of rainwater retained between walls.

    Args:
        walls (list): List of non-negative integers representing wall heights.

    Returns:
        int: Total amount of rainwater retained.
    """
    if not walls or len(walls) < 3:
        return 0

    left = 0
    right = len(walls) - 1
    left_max = walls[left]
    right_max = walls[right]
    water = 0

    while left < right:
        if left_max < right_max:
            left += 1
            if walls[left] < left_max:
                water += left_max - walls[left]
            else:
                left_max = walls[left]
        else:
            right -= 1
            if walls[right] < right_max:
                water += right_max - walls[right]
            else:
                right_max = walls[right]

    return water
