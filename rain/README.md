# Rain

## Description
Given a list of non-negative integers representing the heights of walls with unit width `1`, `rain(walls)` calculates how many square units of water will be retained after it rains.

## Approach
Using the two-pointer technique, we track `left_max` and `right_max` from both ends inward:
- At each step, the side with the smaller maximum height determines the water level at the current position.
- Time complexity: `O(n)`
- Space complexity: `O(1)`

## Files
* `0-rain.py`: Implementation of `def rain(walls)`.
