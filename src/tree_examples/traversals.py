"""Tree traversal functions.

This module provides various tree traversal algorithms for both
BinaryTree and BinarySearchTree structures.
"""

from typing import Any, List, Optional, Callable
from collections import deque


def preorder(tree: Any, visit: Callable[[Any], None] = print) -> None:
    """Preorder traversal: visit root, then left, then right.
    
    Args:
        tree: A BinaryTree or BSTNode to traverse.
        visit: Function to call on each node's value (default: print).
    
    Time Complexity: O(n) where n is the number of nodes
    Space Complexity: O(h) where h is the height (recursion stack)
    
    Example:
        >>> from tree_examples import BinaryTree
        >>> t = BinaryTree('a')
        >>> t.insert_left('b')
        >>> t.insert_right('c')
        >>> preorder(t)  # doctest: +ELLIPSIS
        a b c...
    """
    if tree is not None:
        # Handle different tree types
        if hasattr(tree, 'get_root_val'):
            # BinaryTree
            visit(tree.get_root_val())
            preorder(tree.get_left_child(), visit)
            preorder(tree.get_right_child(), visit)
        elif hasattr(tree, 'val'):
            # BSTNode
            visit(tree.val)
            preorder(tree.left, visit)
            preorder(tree.right, visit)


def inorder(tree: Any, visit: Callable[[Any], None] = print) -> None:
    """Inorder traversal: visit left, then root, then right.
    
    For BSTs, this produces values in sorted order.
    
    Args:
        tree: A BinaryTree or BSTNode to traverse.
        visit: Function to call on each node's value (default: print).
    
    Time Complexity: O(n) where n is the number of nodes
    Space Complexity: O(h) where h is the height (recursion stack)
    
    Example:
        >>> from tree_examples import BinaryTree
        >>> t = BinaryTree('a')
        >>> t.insert_left('b')
        >>> t.insert_right('c')
        >>> inorder(t)  # doctest: +ELLIPSIS
        b a c...
    """
    if tree is not None:
        # Handle different tree types
        if hasattr(tree, 'get_root_val'):
            # BinaryTree
            inorder(tree.get_left_child(), visit)
            visit(tree.get_root_val())
            inorder(tree.get_right_child(), visit)
        elif hasattr(tree, 'val'):
            # BSTNode
            inorder(tree.left, visit)
            visit(tree.val)
            inorder(tree.right, visit)


def postorder(tree: Any, visit: Callable[[Any], None] = print) -> None:
    """Postorder traversal: visit left, then right, then root.
    
    Useful for operations that need to process children before parents
    (e.g., deleting a tree, calculating expression trees).
    
    Args:
        tree: A BinaryTree or BSTNode to traverse.
        visit: Function to call on each node's value (default: print).
    
    Time Complexity: O(n) where n is the number of nodes
    Space Complexity: O(h) where h is the height (recursion stack)
    
    Example:
        >>> from tree_examples import BinaryTree
        >>> t = BinaryTree('a')
        >>> t.insert_left('b')
        >>> t.insert_right('c')
        >>> postorder(t)  # doctest: +ELLIPSIS
        b c a...
    """
    if tree is not None:
        # Handle different tree types
        if hasattr(tree, 'get_root_val'):
            # BinaryTree
            postorder(tree.get_left_child(), visit)
            postorder(tree.get_right_child(), visit)
            visit(tree.get_root_val())
        elif hasattr(tree, 'val'):
            # BSTNode
            postorder(tree.left, visit)
            postorder(tree.right, visit)
            visit(tree.val)


def level_order(tree: Any, visit: Callable[[Any], None] = print) -> None:
    """Level-order (breadth-first) traversal: visit nodes level by level.
    
    Uses a queue to visit nodes in breadth-first order.
    
    Args:
        tree: A BinaryTree or BSTNode to traverse.
        visit: Function to call on each node's value (default: print).
    
    Time Complexity: O(n) where n is the number of nodes
    Space Complexity: O(w) where w is the maximum width of the tree
    
    Example:
        >>> from tree_examples import BinaryTree
        >>> t = BinaryTree('a')
        >>> t.insert_left('b')
        >>> t.insert_right('c')
        >>> level_order(t)  # doctest: +ELLIPSIS
        a b c...
    """
    if tree is None:
        return
    
    queue = deque([tree])
    
    while queue:
        node = queue.popleft()
        
        # Handle different tree types and visit
        if hasattr(node, 'get_root_val'):
            # BinaryTree
            visit(node.get_root_val())
            if node.get_left_child():
                queue.append(node.get_left_child())
            if node.get_right_child():
                queue.append(node.get_right_child())
        elif hasattr(node, 'val'):
            # BSTNode
            visit(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)


def preorder_list(tree: Any) -> List[Any]:
    """Return preorder traversal as a list.
    
    Args:
        tree: A BinaryTree or BSTNode to traverse.
    
    Returns:
        List of values in preorder.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        >>> from tree_examples import BinaryTree
        >>> t = BinaryTree('a')
        >>> t.insert_left('b')
        >>> t.insert_right('c')
        >>> preorder_list(t)
        ['a', 'b', 'c']
    """
    result = []
    preorder(tree, lambda val: result.append(val))
    return result


def inorder_list(tree: Any) -> List[Any]:
    """Return inorder traversal as a list.
    
    Args:
        tree: A BinaryTree or BSTNode to traverse.
    
    Returns:
        List of values in inorder (sorted for BST).
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        >>> from tree_examples import BinaryTree
        >>> t = BinaryTree('a')
        >>> t.insert_left('b')
        >>> t.insert_right('c')
        >>> inorder_list(t)
        ['b', 'a', 'c']
    """
    result = []
    inorder(tree, lambda val: result.append(val))
    return result


def postorder_list(tree: Any) -> List[Any]:
    """Return postorder traversal as a list.
    
    Args:
        tree: A BinaryTree or BSTNode to traverse.
    
    Returns:
        List of values in postorder.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        >>> from tree_examples import BinaryTree
        >>> t = BinaryTree('a')
        >>> t.insert_left('b')
        >>> t.insert_right('c')
        >>> postorder_list(t)
        ['b', 'c', 'a']
    """
    result = []
    postorder(tree, lambda val: result.append(val))
    return result


def level_order_list(tree: Any) -> List[Any]:
    """Return level-order traversal as a list.
    
    Args:
        tree: A BinaryTree or BSTNode to traverse.
    
    Returns:
        List of values in level-order.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        >>> from tree_examples import BinaryTree
        >>> t = BinaryTree('a')
        >>> t.insert_left('b')
        >>> t.insert_right('c')
        >>> level_order_list(t)
        ['a', 'b', 'c']
    """
    result = []
    level_order(tree, lambda val: result.append(val))
    return result


def tree_to_string(tree: Any, prefix: str = "", is_tail: bool = True) -> str:
    """Convert tree to a visual string representation.
    
    Args:
        tree: A BinaryTree or BSTNode to visualize.
        prefix: String prefix for formatting (internal use).
        is_tail: Whether this is the last child (internal use).
    
    Returns:
        String representation of the tree structure.
    
    Example:
        >>> from tree_examples import BinaryTree
        >>> t = BinaryTree('a')
        >>> t.insert_left('b')
        >>> t.insert_right('c')
        >>> print(tree_to_string(t))  # doctest: +ELLIPSIS
        └── a
            ├── b
            └── c
    """
    if tree is None:
        return ""
    
    # Get value and children based on tree type
    if hasattr(tree, 'get_root_val'):
        # BinaryTree
        val = tree.get_root_val()
        left = tree.get_left_child()
        right = tree.get_right_child()
    elif hasattr(tree, 'val'):
        # BSTNode
        val = tree.val
        left = tree.left
        right = tree.right
    else:
        return ""
    
    result = prefix + ("└── " if is_tail else "├── ") + str(val) + "\n"
    
    children = [child for child in [left, right] if child is not None]
    
    for i, child in enumerate(children):
        extension = "    " if is_tail else "│   "
        result += tree_to_string(child, prefix + extension, i == len(children) - 1)
    
    return result
