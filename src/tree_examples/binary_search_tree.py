"""Binary Search Tree (BST) implementation.

This module provides a complete BST with insert, search, delete, and
traversal operations, maintaining the BST property where left children
are less than the parent and right children are greater.
"""

from typing import Any, Optional, List, Tuple
from collections import deque


class BSTNode:
    """Node in a Binary Search Tree.
    
    Each node stores a value and references to left and right children.
    """
    
    def __init__(self, val: Any) -> None:
        """Initialize a BST node with a value.
        
        Args:
            val: The value to store in this node.
        """
        self.val = val
        self.left: Optional['BSTNode'] = None
        self.right: Optional['BSTNode'] = None
    
    def __repr__(self) -> str:
        """Return string representation for debugging."""
        return f"BSTNode({self.val!r})"


class BinarySearchTree:
    """Binary Search Tree with standard BST operations.
    
    Maintains the BST property: for each node, all values in the left
    subtree are less than the node's value, and all values in the right
    subtree are greater than the node's value.
    
    Time Complexity (balanced tree):
        - search: O(log n)
        - insert: O(log n)
        - delete: O(log n)
        - min/max: O(log n)
    
    Time Complexity (worst case - unbalanced):
        - All operations: O(n)
    
    Space Complexity: O(n) where n is the number of nodes
    
    Example:
        >>> bst = BinarySearchTree()
        >>> bst.insert(50)
        >>> bst.insert(30)
        >>> bst.insert(70)
        >>> bst.search(30)
        True
        >>> bst.search(100)
        False
        >>> bst.get_min()
        30
        >>> bst.get_max()
        70
    """
    
    def __init__(self) -> None:
        """Initialize an empty BST."""
        self.root: Optional[BSTNode] = None
    
    def insert(self, val: Any) -> None:
        """Insert a value into the BST.
        
        Args:
            val: The value to insert.
        
        Time Complexity: O(log n) average, O(n) worst case
        Space Complexity: O(log n) for recursion
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.insert(50)
            >>> bst.insert(30)
            >>> bst.insert(70)
            >>> bst.search(30)
            True
        """
        if self.root is None:
            self.root = BSTNode(val)
        else:
            self._insert_recursive(self.root, val)
    
    def _insert_recursive(self, node: BSTNode, val: Any) -> None:
        """Helper method to recursively insert a value.
        
        Args:
            node: The current node in the recursion.
            val: The value to insert.
        """
        if val < node.val:
            if node.left is None:
                node.left = BSTNode(val)
            else:
                self._insert_recursive(node.left, val)
        elif val > node.val:
            if node.right is None:
                node.right = BSTNode(val)
            else:
                self._insert_recursive(node.right, val)
        # If val == node.val, we don't insert duplicates
    
    def search(self, val: Any) -> bool:
        """Search for a value in the BST.
        
        Args:
            val: The value to search for.
        
        Returns:
            bool: True if value is found, False otherwise.
        
        Time Complexity: O(log n) average, O(n) worst case
        Space Complexity: O(log n) for recursion
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.insert(50)
            >>> bst.insert(30)
            >>> bst.search(30)
            True
            >>> bst.search(100)
            False
        """
        return self._search_recursive(self.root, val)
    
    def _search_recursive(self, node: Optional[BSTNode], val: Any) -> bool:
        """Helper method to recursively search for a value.
        
        Args:
            node: The current node in the recursion.
            val: The value to search for.
        
        Returns:
            bool: True if value is found, False otherwise.
        """
        if node is None:
            return False
        if val == node.val:
            return True
        elif val < node.val:
            return self._search_recursive(node.left, val)
        else:
            return self._search_recursive(node.right, val)
    
    def delete(self, val: Any) -> bool:
        """Delete a value from the BST.
        
        Args:
            val: The value to delete.
        
        Returns:
            bool: True if value was found and deleted, False otherwise.
        
        Time Complexity: O(log n) average, O(n) worst case
        Space Complexity: O(log n) for recursion
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.insert(50)
            >>> bst.insert(30)
            >>> bst.insert(70)
            >>> bst.delete(30)
            True
            >>> bst.search(30)
            False
        """
        self.root, deleted = self._delete_recursive(self.root, val)
        return deleted
    
    def _delete_recursive(self, node: Optional[BSTNode], val: Any) -> Tuple[Optional[BSTNode], bool]:
        """Helper method to recursively delete a value.
        
        Args:
            node: The current node in the recursion.
            val: The value to delete.
        
        Returns:
            Tuple of (modified subtree root, whether deletion occurred).
        """
        if node is None:
            return None, False
        
        if val < node.val:
            node.left, deleted = self._delete_recursive(node.left, val)
            return node, deleted
        elif val > node.val:
            node.right, deleted = self._delete_recursive(node.right, val)
            return node, deleted
        else:
            # Found the node to delete
            # Case 1: No children (leaf node)
            if node.left is None and node.right is None:
                return None, True
            
            # Case 2: One child
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            
            # Case 3: Two children
            # Find inorder successor (minimum in right subtree)
            successor = self._find_min_node(node.right)
            node.val = successor.val
            node.right, _ = self._delete_recursive(node.right, successor.val)
            return node, True
    
    def _find_min_node(self, node: BSTNode) -> BSTNode:
        """Find the node with minimum value in a subtree.
        
        Args:
            node: The root of the subtree.
        
        Returns:
            The node with the minimum value.
        """
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def get_min(self) -> Optional[Any]:
        """Return the minimum value in the BST.
        
        Returns:
            The minimum value, or None if tree is empty.
        
        Time Complexity: O(log n) average, O(n) worst case
        Space Complexity: O(1)
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.insert(50)
            >>> bst.insert(30)
            >>> bst.insert(70)
            >>> bst.get_min()
            30
        """
        if self.root is None:
            return None
        return self._find_min_node(self.root).val
    
    def get_max(self) -> Optional[Any]:
        """Return the maximum value in the BST.
        
        Returns:
            The maximum value, or None if tree is empty.
        
        Time Complexity: O(log n) average, O(n) worst case
        Space Complexity: O(1)
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.insert(50)
            >>> bst.insert(30)
            >>> bst.insert(70)
            >>> bst.get_max()
            70
        """
        if self.root is None:
            return None
        
        current = self.root
        while current.right is not None:
            current = current.right
        return current.val
    
    def is_empty(self) -> bool:
        """Check if the BST is empty.
        
        Returns:
            bool: True if tree is empty, False otherwise.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.is_empty()
            True
            >>> bst.insert(50)
            >>> bst.is_empty()
            False
        """
        return self.root is None
    
    def size(self) -> int:
        """Count the total number of nodes in the BST.
        
        Returns:
            int: The number of nodes in the tree.
        
        Time Complexity: O(n)
        Space Complexity: O(log n) for recursion
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.size()
            0
            >>> bst.insert(50)
            >>> bst.insert(30)
            >>> bst.size()
            2
        """
        return self._size_recursive(self.root)
    
    def _size_recursive(self, node: Optional[BSTNode]) -> int:
        """Helper method to recursively count nodes."""
        if node is None:
            return 0
        return 1 + self._size_recursive(node.left) + self._size_recursive(node.right)
    
    def height(self) -> int:
        """Calculate the height of the BST.
        
        Height is the number of edges on the longest path from root to leaf.
        An empty tree has height -1, a single node has height 0.
        
        Returns:
            int: The height of the tree.
        
        Time Complexity: O(n)
        Space Complexity: O(log n) for recursion
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.height()
            -1
            >>> bst.insert(50)
            >>> bst.height()
            0
            >>> bst.insert(30)
            >>> bst.height()
            1
        """
        return self._height_recursive(self.root)
    
    def _height_recursive(self, node: Optional[BSTNode]) -> int:
        """Helper method to recursively calculate height."""
        if node is None:
            return -1
        left_height = self._height_recursive(node.left)
        right_height = self._height_recursive(node.right)
        return 1 + max(left_height, right_height)
    
    def inorder_traversal(self) -> List[Any]:
        """Return inorder traversal of the BST (sorted order).
        
        Returns:
            List of values in sorted order.
        
        Time Complexity: O(n)
        Space Complexity: O(n)
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.insert(50)
            >>> bst.insert(30)
            >>> bst.insert(70)
            >>> bst.inorder_traversal()
            [30, 50, 70]
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node: Optional[BSTNode], result: List[Any]) -> None:
        """Helper method for inorder traversal."""
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.val)
            self._inorder_recursive(node.right, result)
    
    def is_valid_bst(self) -> bool:
        """Check if the tree maintains the BST property.
        
        Returns:
            bool: True if tree is a valid BST, False otherwise.
        
        Time Complexity: O(n)
        Space Complexity: O(log n) for recursion
        
        Example:
            >>> bst = BinarySearchTree()
            >>> bst.insert(50)
            >>> bst.insert(30)
            >>> bst.insert(70)
            >>> bst.is_valid_bst()
            True
        """
        return self._is_valid_bst_recursive(self.root, float('-inf'), float('inf'))
    
    def _is_valid_bst_recursive(self, node: Optional[BSTNode], min_val: float, max_val: float) -> bool:
        """Helper method to validate BST property."""
        if node is None:
            return True
        
        if node.val <= min_val or node.val >= max_val:
            return False
        
        return (self._is_valid_bst_recursive(node.left, min_val, node.val) and
                self._is_valid_bst_recursive(node.right, node.val, max_val))
    
    def __len__(self) -> int:
        """Return the number of nodes in the BST."""
        return self.size()
    
    def __contains__(self, val: Any) -> bool:
        """Check if a value is in the BST using 'in' operator."""
        return self.search(val)
    
    def __repr__(self) -> str:
        """Return string representation of the BST."""
        return f"BinarySearchTree(size={self.size()})"
