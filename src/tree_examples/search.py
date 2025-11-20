"""Binary search algorithms for sorted sequences.

This module provides iterative and recursive implementations of binary search.
"""

from typing import Any, List, Optional


def binary_search(sorted_list: List[Any], target: Any) -> Optional[int]:
    """Search for target in sorted list using iterative binary search.
    
    Args:
        sorted_list: A list sorted in ascending order.
        target: The value to search for.
    
    Returns:
        Index of target if found, None otherwise.
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> binary_search([1, 3, 5, 7, 9], 5)
        2
        >>> binary_search([1, 3, 5, 7, 9], 4) is None
        True
        >>> binary_search([], 5) is None
        True
        >>> binary_search([5], 5)
        0
    """
    if not sorted_list:
        return None
    
    left, right = 0, len(sorted_list) - 1
    
    while left <= right:
        mid = (left + right) // 2
        mid_val = sorted_list[mid]
        
        if mid_val == target:
            return mid
        elif mid_val < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return None


def binary_search_recursive(
    sorted_list: List[Any],
    target: Any,
    left: Optional[int] = None,
    right: Optional[int] = None
) -> Optional[int]:
    """Search for target in sorted list using recursive binary search.
    
    Args:
        sorted_list: A list sorted in ascending order.
        target: The value to search for.
        left: Left boundary of search range (internal use).
        right: Right boundary of search range (internal use).
    
    Returns:
        Index of target if found, None otherwise.
    
    Time Complexity: O(log n)
    Space Complexity: O(log n) due to recursion stack
    
    Example:
        >>> binary_search_recursive([1, 3, 5, 7, 9], 5)
        2
        >>> binary_search_recursive([1, 3, 5, 7, 9], 4) is None
        True
        >>> binary_search_recursive([], 5) is None
        True
        >>> binary_search_recursive([5], 5)
        0
    """
    if not sorted_list:
        return None
    
    # Initialize boundaries on first call
    if left is None:
        left = 0
    if right is None:
        right = len(sorted_list) - 1
    
    # Base case: search space exhausted
    if left > right:
        return None
    
    mid = (left + right) // 2
    mid_val = sorted_list[mid]
    
    if mid_val == target:
        return mid
    elif mid_val < target:
        return binary_search_recursive(sorted_list, target, mid + 1, right)
    else:
        return binary_search_recursive(sorted_list, target, left, mid - 1)


def binary_search_leftmost(sorted_list: List[Any], target: Any) -> Optional[int]:
    """Find leftmost occurrence of target in sorted list with duplicates.
    
    If target appears multiple times, returns index of first occurrence.
    
    Args:
        sorted_list: A list sorted in ascending order (may have duplicates).
        target: The value to search for.
    
    Returns:
        Index of leftmost target if found, None otherwise.
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> binary_search_leftmost([1, 2, 2, 2, 3, 4], 2)
        1
        >>> binary_search_leftmost([1, 2, 3, 4, 5], 2)
        1
        >>> binary_search_leftmost([1, 2, 3, 4, 5], 0) is None
        True
    """
    if not sorted_list:
        return None
    
    left, right = 0, len(sorted_list) - 1
    result = None
    
    while left <= right:
        mid = (left + right) // 2
        mid_val = sorted_list[mid]
        
        if mid_val == target:
            result = mid  # Found one, but keep searching left
            right = mid - 1
        elif mid_val < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result


def binary_search_rightmost(sorted_list: List[Any], target: Any) -> Optional[int]:
    """Find rightmost occurrence of target in sorted list with duplicates.
    
    If target appears multiple times, returns index of last occurrence.
    
    Args:
        sorted_list: A list sorted in ascending order (may have duplicates).
        target: The value to search for.
    
    Returns:
        Index of rightmost target if found, None otherwise.
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> binary_search_rightmost([1, 2, 2, 2, 3, 4], 2)
        3
        >>> binary_search_rightmost([1, 2, 3, 4, 5], 2)
        1
        >>> binary_search_rightmost([1, 2, 3, 4, 5], 6) is None
        True
    """
    if not sorted_list:
        return None
    
    left, right = 0, len(sorted_list) - 1
    result = None
    
    while left <= right:
        mid = (left + right) // 2
        mid_val = sorted_list[mid]
        
        if mid_val == target:
            result = mid  # Found one, but keep searching right
            left = mid + 1
        elif mid_val < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result


def binary_search_range(sorted_list: List[Any], target: Any) -> tuple[Optional[int], Optional[int]]:
    """Find range of indices where target appears in sorted list.
    
    Args:
        sorted_list: A list sorted in ascending order (may have duplicates).
        target: The value to search for.
    
    Returns:
        Tuple of (first_index, last_index) if found, (None, None) otherwise.
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> binary_search_range([1, 2, 2, 2, 3, 4], 2)
        (1, 3)
        >>> binary_search_range([1, 2, 3, 4, 5], 2)
        (1, 1)
        >>> binary_search_range([1, 2, 3, 4, 5], 0)
        (None, None)
    """
    left_idx = binary_search_leftmost(sorted_list, target)
    if left_idx is None:
        return (None, None)
    
    right_idx = binary_search_rightmost(sorted_list, target)
    return (left_idx, right_idx)


def binary_search_insert_position(sorted_list: List[Any], target: Any) -> int:
    """Find position where target should be inserted to maintain sorted order.
    
    Args:
        sorted_list: A list sorted in ascending order.
        target: The value to find insertion position for.
    
    Returns:
        Index where target should be inserted.
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> binary_search_insert_position([1, 3, 5, 7], 4)
        2
        >>> binary_search_insert_position([1, 3, 5, 7], 0)
        0
        >>> binary_search_insert_position([1, 3, 5, 7], 8)
        4
        >>> binary_search_insert_position([], 5)
        0
    """
    if not sorted_list:
        return 0
    
    left, right = 0, len(sorted_list) - 1
    
    while left <= right:
        mid = (left + right) // 2
        mid_val = sorted_list[mid]
        
        if mid_val == target:
            return mid
        elif mid_val < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return left
