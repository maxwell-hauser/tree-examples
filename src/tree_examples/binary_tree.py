"""Binary tree implementation with basic operations.

This module provides a simple node-based binary tree structure with
insertion and access methods.
"""

from typing import Any, Optional, List


class BinaryTree:
    """Node-based binary tree.
    
    Each node stores a value (key) plus optional left/right child references.
    This implementation allows flexible tree construction by inserting nodes
    as children of existing nodes.
    
    Time Complexity:
        - insert_left: O(1)
        - insert_right: O(1)
        - get_left_child: O(1)
        - get_right_child: O(1)
        - get_root_val: O(1)
        - set_root_val: O(1)
    
    Space Complexity: O(n) where n is the number of nodes
    
    Example:
        >>> tree = BinaryTree('a')
        >>> tree.insert_left('b')
        >>> tree.insert_right('c')
        >>> tree.get_left_child().get_root_val()
        'b'
        >>> tree.get_right_child().get_root_val()
        'c'
    """
    
    def __init__(self, root_val: Any) -> None:
        """Initialize a binary tree node with a value.
        
        Args:
            root_val: The value to store in this node.
        
        Example:
            >>> tree = BinaryTree(42)
            >>> tree.get_root_val()
            42
        """
        self.key = root_val
        self.left_child: Optional['BinaryTree'] = None
        self.right_child: Optional['BinaryTree'] = None
    
    def insert_left(self, new_val: Any) -> None:
        """Create new binary tree and insert it as left child of current node.
        
        If a left child already exists, the new node is inserted between
        the current node and the existing left child, pushing the existing
        child down one level.
        
        Args:
            new_val: The value for the new left child node.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> tree = BinaryTree('a')
            >>> tree.insert_left('b')
            >>> tree.get_left_child().get_root_val()
            'b'
            >>> tree.insert_left('x')  # Pushes 'b' down
            >>> tree.get_left_child().get_root_val()
            'x'
            >>> tree.get_left_child().get_left_child().get_root_val()
            'b'
        """
        if self.left_child is None:
            self.left_child = BinaryTree(new_val)
        else:
            # Create new node and push existing left child down
            new_node = BinaryTree(new_val)
            new_node.left_child = self.left_child
            self.left_child = new_node
    
    def insert_right(self, new_val: Any) -> None:
        """Create new binary tree and insert it as right child of current node.
        
        If a right child already exists, the new node is inserted between
        the current node and the existing right child, pushing the existing
        child down one level.
        
        Args:
            new_val: The value for the new right child node.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> tree = BinaryTree('a')
            >>> tree.insert_right('c')
            >>> tree.get_right_child().get_root_val()
            'c'
            >>> tree.insert_right('y')  # Pushes 'c' down
            >>> tree.get_right_child().get_root_val()
            'y'
            >>> tree.get_right_child().get_right_child().get_root_val()
            'c'
        """
        if self.right_child is None:
            self.right_child = BinaryTree(new_val)
        else:
            # Create new node and push existing right child down
            new_node = BinaryTree(new_val)
            new_node.right_child = self.right_child
            self.right_child = new_node
    
    def get_left_child(self) -> Optional['BinaryTree']:
        """Return the left child subtree.
        
        Returns:
            The left child BinaryTree node, or None if no left child exists.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> tree = BinaryTree('a')
            >>> tree.insert_left('b')
            >>> left = tree.get_left_child()
            >>> left.get_root_val()
            'b'
        """
        return self.left_child
    
    def get_right_child(self) -> Optional['BinaryTree']:
        """Return the right child subtree.
        
        Returns:
            The right child BinaryTree node, or None if no right child exists.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> tree = BinaryTree('a')
            >>> tree.insert_right('c')
            >>> right = tree.get_right_child()
            >>> right.get_root_val()
            'c'
        """
        return self.right_child
    
    def set_root_val(self, new_val: Any) -> None:
        """Modify the value stored at the current node.
        
        Args:
            new_val: The new value to store in this node.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> tree = BinaryTree('a')
            >>> tree.set_root_val('z')
            >>> tree.get_root_val()
            'z'
        """
        self.key = new_val
    
    def get_root_val(self) -> Any:
        """Return the value stored at this node.
        
        Returns:
            The value stored in this node.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> tree = BinaryTree(42)
            >>> tree.get_root_val()
            42
        """
        return self.key
    
    def is_leaf(self) -> bool:
        """Check if this node is a leaf (has no children).
        
        Returns:
            bool: True if node has no children, False otherwise.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> tree = BinaryTree('a')
            >>> tree.is_leaf()
            True
            >>> tree.insert_left('b')
            >>> tree.is_leaf()
            False
        """
        return self.left_child is None and self.right_child is None
    
    def height(self) -> int:
        """Calculate the height of the tree rooted at this node.
        
        Height is defined as the number of edges on the longest path
        from this node to a leaf. A single node has height 0.
        
        Returns:
            int: The height of the tree.
        
        Time Complexity: O(n) where n is the number of nodes in subtree
        Space Complexity: O(h) where h is the height (recursion depth)
        
        Example:
            >>> tree = BinaryTree('a')
            >>> tree.height()
            0
            >>> tree.insert_left('b')
            >>> tree.height()
            1
            >>> tree.get_left_child().insert_left('d')
            >>> tree.height()
            2
        """
        if self.is_leaf():
            return 0
        
        left_height = self.left_child.height() if self.left_child else -1
        right_height = self.right_child.height() if self.right_child else -1
        
        return 1 + max(left_height, right_height)
    
    def size(self) -> int:
        """Count the total number of nodes in the tree rooted at this node.
        
        Returns:
            int: The number of nodes in the tree.
        
        Time Complexity: O(n) where n is the number of nodes
        Space Complexity: O(h) where h is the height (recursion depth)
        
        Example:
            >>> tree = BinaryTree('a')
            >>> tree.size()
            1
            >>> tree.insert_left('b')
            >>> tree.insert_right('c')
            >>> tree.size()
            3
        """
        left_size = self.left_child.size() if self.left_child else 0
        right_size = self.right_child.size() if self.right_child else 0
        return 1 + left_size + right_size
    
    def __repr__(self) -> str:
        """Return string representation for debugging.
        
        Returns:
            String representation of the node.
        
        Example:
            >>> tree = BinaryTree('a')
            >>> repr(tree)
            "BinaryTree('a')"
        """
        return f"BinaryTree({self.key!r})"
    
    def __str__(self) -> str:
        """Return string representation of the tree.
        
        Returns:
            String showing the tree structure.
        
        Example:
            >>> tree = BinaryTree('a')
            >>> str(tree)
            "BinaryTree('a')"
        """
        return f"BinaryTree({self.key!r})"
