"""
Binary search implementation.

This module provides an iterative binary_search function for searching
sorted sequences. It returns a boolean indicating whether the item exists.

Example:
    >>> nums = [0, 1, 2, 8, 13, 17, 19, 32, 42]
    >>> binary_search(nums, 13)
    True
    >>> binary_search(nums, 3)
    False
"""
from typing import Sequence, Any


def binary_search(a_list: Sequence[Any], item: Any) -> bool:
    """Return True if item is present in the sorted sequence a_list.

    The function assumes a_list is sorted in non-decreasing order.

    Args:
        a_list: A sorted sequence of comparable elements.
        item: The value to search for.

    Returns:
        bool: True if found, False otherwise.

    Example:
        >>> binary_search([1, 3, 5, 7], 5)
        True
        >>> binary_search([1, 3, 5, 7], 2)
        False
    """
    first = 0
    last = len(a_list) - 1

    while first <= last:
        midpoint = (first + last) // 2
        if a_list[midpoint] == item:
            return True
        if item < a_list[midpoint]:
            last = midpoint - 1
        else:
            first = midpoint + 1
    return False


if __name__ == "__main__":
    # Basic test cases for demonstration
    test_list = [0, 1, 2, 8, 13, 17, 19, 32, 42]
    print("Expect False:", binary_search(test_list, 3))
    print("Expect True:", binary_search(test_list, 13))
