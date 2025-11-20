"""Tree Examples - Comprehensive binary tree and BST implementations.

This package provides multiple tree data structures and algorithms:
- BinaryTree: Basic binary tree with insertion and traversal
- BinarySearchTree: BST with search, insert, delete operations
- Traversal functions: preorder, inorder, postorder, level-order
- Binary search algorithm for sorted sequences
- Tree visualization and analysis utilities

All implementations include type hints, comprehensive docstrings, and complexity analysis.
"""

from typing import Any, List, Optional, Callable

__version__ = "0.1.0"

# Import tree classes
from tree_examples.binary_tree import BinaryTree
from tree_examples.binary_search_tree import BinarySearchTree, BSTNode
from tree_examples.traversals import (
    preorder, inorder, postorder, level_order,
    preorder_list, inorder_list, postorder_list, level_order_list,
    tree_to_string
)
from tree_examples.search import (
    binary_search,
    binary_search_recursive,
    binary_search_leftmost,
    binary_search_rightmost,
    binary_search_range,
    binary_search_insert_position
)

__all__ = [
    # Classes
    "BinaryTree",
    "BinarySearchTree",
    "BSTNode",
    # Traversal functions
    "preorder",
    "inorder",
    "postorder",
    "level_order",
    "preorder_list",
    "inorder_list",
    "postorder_list",
    "level_order_list",
    "tree_to_string",
    # Search functions
    "binary_search",
    "binary_search_recursive",
    "binary_search_leftmost",
    "binary_search_rightmost",
    "binary_search_range",
    "binary_search_insert_position",
]
