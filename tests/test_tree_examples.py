"""Comprehensive test suite for tree_examples package."""

import pytest
from tree_examples import (
    BinaryTree,
    BinarySearchTree,
    BSTNode,
    preorder, inorder, postorder, level_order,
    preorder_list, inorder_list, postorder_list, level_order_list,
    tree_to_string,
    binary_search, binary_search_recursive,
    binary_search_leftmost, binary_search_rightmost,
    binary_search_range, binary_search_insert_position
)


class TestBinaryTree:
    """Tests for BinaryTree class."""
    
    def test_create_tree(self):
        """Test basic tree creation."""
        tree = BinaryTree('a')
        assert tree.get_root_val() == 'a'
        assert tree.get_left_child() is None
        assert tree.get_right_child() is None
    
    def test_insert_left(self):
        """Test inserting left child."""
        tree = BinaryTree('a')
        tree.insert_left('b')
        assert tree.get_left_child().get_root_val() == 'b'
    
    def test_insert_right(self):
        """Test inserting right child."""
        tree = BinaryTree('a')
        tree.insert_right('c')
        assert tree.get_right_child().get_root_val() == 'c'
    
    def test_insert_left_pushdown(self):
        """Test that inserting left pushes existing child down."""
        tree = BinaryTree('a')
        tree.insert_left('b')
        tree.insert_left('x')
        assert tree.get_left_child().get_root_val() == 'x'
        assert tree.get_left_child().get_left_child().get_root_val() == 'b'
    
    def test_insert_right_pushdown(self):
        """Test that inserting right pushes existing child down."""
        tree = BinaryTree('a')
        tree.insert_right('c')
        tree.insert_right('y')
        assert tree.get_right_child().get_root_val() == 'y'
        assert tree.get_right_child().get_right_child().get_root_val() == 'c'
    
    def test_set_root_val(self):
        """Test setting root value."""
        tree = BinaryTree('a')
        tree.set_root_val('z')
        assert tree.get_root_val() == 'z'
    
    def test_is_leaf(self):
        """Test leaf detection."""
        tree = BinaryTree('a')
        assert tree.is_leaf()
        tree.insert_left('b')
        assert not tree.is_leaf()
    
    def test_height_single_node(self):
        """Test height of single node tree."""
        tree = BinaryTree('a')
        assert tree.height() == 0
    
    def test_height_multiple_nodes(self):
        """Test height calculation."""
        tree = BinaryTree('a')
        tree.insert_left('b')
        tree.insert_right('c')
        assert tree.height() == 1
        tree.get_left_child().insert_left('d')
        assert tree.height() == 2
    
    def test_size(self):
        """Test size calculation."""
        tree = BinaryTree('a')
        assert tree.size() == 1
        tree.insert_left('b')
        tree.insert_right('c')
        assert tree.size() == 3
        tree.get_left_child().insert_left('d')
        assert tree.size() == 4
    
    def test_complex_tree(self):
        """Test a more complex tree structure."""
        tree = BinaryTree(1)
        tree.insert_left(2)
        tree.insert_right(3)
        tree.get_left_child().insert_left(4)
        tree.get_left_child().insert_right(5)
        tree.get_right_child().insert_left(6)
        tree.get_right_child().insert_right(7)
        
        assert tree.size() == 7
        assert tree.height() == 2
        assert tree.get_left_child().get_left_child().get_root_val() == 4


class TestBinarySearchTree:
    """Tests for BinarySearchTree class."""
    
    def test_create_empty_tree(self):
        """Test creating an empty BST."""
        bst = BinarySearchTree()
        assert bst.is_empty()
        assert len(bst) == 0
    
    def test_insert_single_value(self):
        """Test inserting a single value."""
        bst = BinarySearchTree()
        bst.insert(5)
        assert not bst.is_empty()
        assert len(bst) == 1
        assert 5 in bst
    
    def test_insert_multiple_values(self):
        """Test inserting multiple values."""
        bst = BinarySearchTree()
        values = [5, 3, 7, 1, 4, 6, 9]
        for val in values:
            bst.insert(val)
        assert len(bst) == 7
        for val in values:
            assert val in bst
    
    def test_insert_duplicates(self):
        """Test that duplicates are not inserted."""
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(5)
        assert len(bst) == 1
    
    def test_search_found(self):
        """Test searching for existing values."""
        bst = BinarySearchTree()
        values = [5, 3, 7, 1, 4, 6, 9]
        for val in values:
            bst.insert(val)
        
        for val in values:
            assert bst.search(val)
    
    def test_search_not_found(self):
        """Test searching for non-existing values."""
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        
        assert not bst.search(10)
        assert not bst.search(0)
        assert not bst.search(4)
    
    def test_delete_leaf(self):
        """Test deleting a leaf node."""
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        
        bst.delete(3)
        assert 3 not in bst
        assert len(bst) == 2
    
    def test_delete_node_with_one_child(self):
        """Test deleting a node with one child."""
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(1)
        
        bst.delete(3)
        assert 3 not in bst
        assert 1 in bst
        assert len(bst) == 2
    
    def test_delete_node_with_two_children(self):
        """Test deleting a node with two children."""
        bst = BinarySearchTree()
        values = [5, 3, 7, 1, 4, 6, 9]
        for val in values:
            bst.insert(val)
        
        bst.delete(7)
        assert 7 not in bst
        assert 6 in bst
        assert 9 in bst
        assert len(bst) == 6
    
    def test_delete_root(self):
        """Test deleting the root node."""
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        
        bst.delete(5)
        assert 5 not in bst
        assert 3 in bst
        assert 7 in bst
        assert len(bst) == 2
    
    def test_delete_nonexistent(self):
        """Test deleting a value that doesn't exist."""
        bst = BinarySearchTree()
        bst.insert(5)
        bst.delete(10)
        assert len(bst) == 1
    
    def test_get_min(self):
        """Test finding minimum value."""
        bst = BinarySearchTree()
        values = [5, 3, 7, 1, 4, 6, 9]
        for val in values:
            bst.insert(val)
        assert bst.get_min() == 1
    
    def test_get_max(self):
        """Test finding maximum value."""
        bst = BinarySearchTree()
        values = [5, 3, 7, 1, 4, 6, 9]
        for val in values:
            bst.insert(val)
        assert bst.get_max() == 9
    
    def test_get_min_empty_tree(self):
        """Test getting min from empty tree."""
        bst = BinarySearchTree()
        assert bst.get_min() is None
    
    def test_get_max_empty_tree(self):
        """Test getting max from empty tree."""
        bst = BinarySearchTree()
        assert bst.get_max() is None
    
    def test_height(self):
        """Test height calculation."""
        bst = BinarySearchTree()
        assert bst.height() == -1  # Empty tree
        
        bst.insert(5)
        assert bst.height() == 0
        
        bst.insert(3)
        bst.insert(7)
        assert bst.height() == 1
        
        bst.insert(1)
        assert bst.height() == 2
    
    def test_inorder_traversal(self):
        """Test inorder traversal returns sorted values."""
        bst = BinarySearchTree()
        values = [5, 3, 7, 1, 4, 6, 9]
        for val in values:
            bst.insert(val)
        
        result = bst.inorder_traversal()
        assert result == sorted(values)
    
    def test_is_valid_bst(self):
        """Test BST validation."""
        bst = BinarySearchTree()
        values = [5, 3, 7, 1, 4, 6, 9]
        for val in values:
            bst.insert(val)
        
        assert bst.is_valid_bst()
    
    def test_contains_operator(self):
        """Test __contains__ operator."""
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        
        assert 5 in bst
        assert 3 in bst
        assert 7 not in bst


class TestTraversals:
    """Tests for traversal functions."""
    
    def test_preorder_list(self):
        """Test preorder traversal list."""
        tree = BinaryTree('a')
        tree.insert_left('b')
        tree.insert_right('c')
        
        result = preorder_list(tree)
        assert result == ['a', 'b', 'c']
    
    def test_inorder_list(self):
        """Test inorder traversal list."""
        tree = BinaryTree('a')
        tree.insert_left('b')
        tree.insert_right('c')
        
        result = inorder_list(tree)
        assert result == ['b', 'a', 'c']
    
    def test_postorder_list(self):
        """Test postorder traversal list."""
        tree = BinaryTree('a')
        tree.insert_left('b')
        tree.insert_right('c')
        
        result = postorder_list(tree)
        assert result == ['b', 'c', 'a']
    
    def test_level_order_list(self):
        """Test level-order traversal list."""
        tree = BinaryTree('a')
        tree.insert_left('b')
        tree.insert_right('c')
        
        result = level_order_list(tree)
        assert result == ['a', 'b', 'c']
    
    def test_preorder_bst(self):
        """Test preorder on BST."""
        bst = BinarySearchTree()
        for val in [5, 3, 7, 1, 4, 6, 9]:
            bst.insert(val)
        
        result = preorder_list(bst.root)
        assert result[0] == 5  # Root first
    
    def test_inorder_bst(self):
        """Test inorder on BST gives sorted values."""
        bst = BinarySearchTree()
        values = [5, 3, 7, 1, 4, 6, 9]
        for val in values:
            bst.insert(val)
        
        result = inorder_list(bst.root)
        assert result == sorted(values)
    
    def test_postorder_bst(self):
        """Test postorder on BST."""
        bst = BinarySearchTree()
        for val in [5, 3, 7, 1, 4, 6, 9]:
            bst.insert(val)
        
        result = postorder_list(bst.root)
        assert result[-1] == 5  # Root last
    
    def test_level_order_bst(self):
        """Test level-order on BST."""
        bst = BinarySearchTree()
        for val in [5, 3, 7]:
            bst.insert(val)
        
        result = level_order_list(bst.root)
        assert result == [5, 3, 7]
    
    def test_traversal_empty_tree(self):
        """Test traversals on empty tree."""
        assert preorder_list(None) == []
        assert inorder_list(None) == []
        assert postorder_list(None) == []
        assert level_order_list(None) == []
    
    def test_tree_to_string(self):
        """Test tree visualization."""
        tree = BinaryTree('a')
        tree.insert_left('b')
        tree.insert_right('c')
        
        result = tree_to_string(tree)
        assert 'a' in result
        assert 'b' in result
        assert 'c' in result


class TestBinarySearch:
    """Tests for binary search functions."""
    
    def test_binary_search_found(self):
        """Test finding existing values."""
        arr = [1, 3, 5, 7, 9, 11, 13]
        assert binary_search(arr, 1) == 0
        assert binary_search(arr, 7) == 3
        assert binary_search(arr, 13) == 6
    
    def test_binary_search_not_found(self):
        """Test searching for non-existing values."""
        arr = [1, 3, 5, 7, 9]
        assert binary_search(arr, 0) is None
        assert binary_search(arr, 4) is None
        assert binary_search(arr, 10) is None
    
    def test_binary_search_empty(self):
        """Test searching in empty list."""
        assert binary_search([], 5) is None
    
    def test_binary_search_single_element(self):
        """Test searching in single element list."""
        assert binary_search([5], 5) == 0
        assert binary_search([5], 3) is None
    
    def test_binary_search_recursive_found(self):
        """Test recursive search for existing values."""
        arr = [1, 3, 5, 7, 9, 11, 13]
        assert binary_search_recursive(arr, 1) == 0
        assert binary_search_recursive(arr, 7) == 3
        assert binary_search_recursive(arr, 13) == 6
    
    def test_binary_search_recursive_not_found(self):
        """Test recursive search for non-existing values."""
        arr = [1, 3, 5, 7, 9]
        assert binary_search_recursive(arr, 0) is None
        assert binary_search_recursive(arr, 4) is None
        assert binary_search_recursive(arr, 10) is None
    
    def test_binary_search_leftmost(self):
        """Test finding leftmost occurrence."""
        arr = [1, 2, 2, 2, 3, 4, 5]
        assert binary_search_leftmost(arr, 2) == 1
        assert binary_search_leftmost(arr, 1) == 0
        assert binary_search_leftmost(arr, 5) == 6
    
    def test_binary_search_rightmost(self):
        """Test finding rightmost occurrence."""
        arr = [1, 2, 2, 2, 3, 4, 5]
        assert binary_search_rightmost(arr, 2) == 3
        assert binary_search_rightmost(arr, 1) == 0
        assert binary_search_rightmost(arr, 5) == 6
    
    def test_binary_search_range(self):
        """Test finding range of occurrences."""
        arr = [1, 2, 2, 2, 3, 4, 5]
        assert binary_search_range(arr, 2) == (1, 3)
        assert binary_search_range(arr, 1) == (0, 0)
        assert binary_search_range(arr, 6) == (None, None)
    
    def test_binary_search_insert_position(self):
        """Test finding insertion position."""
        arr = [1, 3, 5, 7, 9]
        assert binary_search_insert_position(arr, 0) == 0
        assert binary_search_insert_position(arr, 4) == 2
        assert binary_search_insert_position(arr, 10) == 5
        assert binary_search_insert_position([], 5) == 0


class TestComplexScenarios:
    """Tests for complex scenarios and edge cases."""
    
    def test_bst_delete_all_nodes(self):
        """Test deleting all nodes from BST."""
        bst = BinarySearchTree()
        values = [5, 3, 7, 1, 4, 6, 9]
        for val in values:
            bst.insert(val)
        
        for val in values:
            bst.delete(val)
        
        assert bst.is_empty()
        assert len(bst) == 0
    
    def test_bst_operations_sequence(self):
        """Test sequence of mixed operations."""
        bst = BinarySearchTree()
        
        # Insert
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        assert len(bst) == 3
        
        # Delete
        bst.delete(3)
        assert len(bst) == 2
        
        # Re-insert
        bst.insert(3)
        assert len(bst) == 3
        
        # Search
        assert bst.search(3)
        assert bst.search(5)
        assert bst.search(7)
    
    def test_tree_with_numeric_values(self):
        """Test tree operations with numeric values."""
        tree = BinaryTree(10)
        tree.insert_left(5)
        tree.insert_right(15)
        tree.get_left_child().insert_left(3)
        tree.get_left_child().insert_right(7)
        
        result = inorder_list(tree)
        assert result == [3, 5, 7, 10, 15]
    
    def test_deep_tree(self):
        """Test operations on a deep tree."""
        tree = BinaryTree(1)
        current = tree
        for i in range(2, 11):
            current.insert_left(i)
            current = current.get_left_child()
        
        assert tree.height() == 9
        assert tree.size() == 10
    
    def test_wide_tree(self):
        """Test operations on a wide tree."""
        bst = BinarySearchTree()
        # Create balanced tree
        values = [50, 25, 75, 10, 30, 60, 80, 5, 15, 27, 35]
        for val in values:
            bst.insert(val)
        
        assert bst.height() <= 4
        assert len(bst) == len(values)
        
        # Verify all values present
        for val in values:
            assert val in bst
