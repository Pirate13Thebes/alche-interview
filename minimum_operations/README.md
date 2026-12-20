# Minimum Operations

## Description
In a text file starting with a single character `H`, a text editor can execute only two operations: **Copy All** and **Paste**.
Given a number `n`, `minOperations(n)` calculates the fewest number of operations needed to result in exactly `n` `H` characters in the file.

## Approach
Reaching `n` characters from `1` character using **Copy All** (`+1` operation) followed by `k - 1` **Paste** operations (`+(k - 1)` operations) multiplies the current number of characters by `k` at a cost of `k` operations.
Therefore, the minimum number of operations to reach `n` is the **sum of the prime factors of `n`** (or `0` if `n <= 1`).

## Files
* `0-minoperations.py`: Implementation of `def minOperations(n)`.
