# Tree Examples 🌳

[![CI](https://github.com/mhauserambers/tree-examples/actions/workflows/ci.yml/badge.svg)](https://github.com/mhauserambers/tree-examples/actions/workflows/ci.yml)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Comprehensive Python implementations of tree data structures including binary trees, binary search trees (BST), traversal algorithms, and binary search utilities. Features complete type hints, extensive documentation, and 55 passing tests.

**Authored 20 November, 2025 by Maxwell Hauser**

## Features

- **BinaryTree**: Flexible binary tree with push-down insertion
- **BinarySearchTree**: Full BST with insert, search, delete (handles all 3 deletion cases)
- **Traversals**: Preorder, inorder, postorder, level-order (breadth-first)
- **Binary Search**: Standard, recursive, leftmost, rightmost, range, insert position
- **Tree Visualization**: ASCII art representation
- **Interactive CLI**: 9 demonstration sections
- **Complete Documentation**: Type hints, docstrings, complexity analysis
- **Comprehensive Tests**: 55 test cases with 100% pass rate

## Installation

### From PyPI (when published)

```bash
pip install tree-examples
```

### From Source

```bash
git clone https://github.com/mhauserambers/tree-examples.git
cd tree-examples
pip install -e .
```

## Quick Start

### Binary Tree

```python
from tree_examples import BinaryTree, inorder_list

# Create tree structure
tree = BinaryTree('A')
tree.insert_left('B')
tree.insert_right('C')
tree.get_left_child().insert_left('D')
tree.get_left_child().insert_right('E')

# Get properties
print(f"Height: {tree.height()}")      # 2
print(f"Size: {tree.size()}")          # 5
print(f"Inorder: {inorder_list(tree)}") # ['D', 'B', 'E', 'A', 'C']
```

### Binary Search Tree

```python
from tree_examples import BinarySearchTree

# Create and populate BST
bst = BinarySearchTree()
for value in [50, 30, 70, 20, 40, 60, 80]:
    bst.insert(value)

# Search operations
print(bst.search(40))        # True
print(bst.search(100))       # False
print(30 in bst)             # True (using __contains__)

# Range queries
print(bst.get_min())         # 20
print(bst.get_max())         # 80

# Delete operations (handles leaf, one child, two children cases)
bst.delete(30)
bst.delete(50)

# Get sorted values
print(bst.inorder_traversal())  # [20, 40, 60, 70, 80]
```

### Tree Traversals

```python
from tree_examples import BinaryTree, preorder_list, inorder_list, postorder_list, level_order_list

tree = BinaryTree(1)
tree.insert_left(2)
tree.insert_right(3)
tree.get_left_child().insert_left(4)
tree.get_left_child().insert_right(5)

# Different traversal orders
print(preorder_list(tree))    # [1, 2, 4, 5, 3] - Root first
print(inorder_list(tree))     # [4, 2, 5, 1, 3] - Sorted for BST
print(postorder_list(tree))   # [4, 5, 2, 3, 1] - Children first
print(level_order_list(tree)) # [1, 2, 3, 4, 5] - Level by level
```

### Binary Search

```python
from tree_examples import (
    binary_search,
    binary_search_recursive,
    binary_search_leftmost,
    binary_search_rightmost,
    binary_search_range
)

# Standard search
arr = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(arr, 7))              # 3 (index)
print(binary_search_recursive(arr, 5))    # 2 (index)

# Handling duplicates
arr_dup = [1, 2, 2, 2, 3, 4, 5]
print(binary_search_leftmost(arr_dup, 2))   # 1 (first occurrence)
print(binary_search_rightmost(arr_dup, 2))  # 3 (last occurrence)
print(binary_search_range(arr_dup, 2))      # (1, 3) - range of indices
```

### Tree Visualization

```python
from tree_examples import BinaryTree, tree_to_string

tree = BinaryTree('A')
tree.insert_left('B')
tree.insert_right('C')
tree.get_left_child().insert_left('D')

print(tree_to_string(tree))
# Output:
# └── A
#     ├── B
#     │   └── D
#     └── C
```

## Interactive Demo

Run the interactive CLI to explore all features:

```bash
tree-demo
```

Or run specific demonstrations:

```bash
tree-demo 1    # Binary Tree Basics
tree-demo 4    # BST Operations
tree-demo 8    # Complexity Analysis
tree-demo A    # Run all demos
```

Available demonstrations:
1. Binary Tree Basics
2. Binary Tree Push-Down Insertion
3. Tree Traversal Methods
4. Binary Search Tree - Insert & Search
5. Binary Search Tree - Delete Operations
6. Binary Search on Sorted Lists
7. Binary Search - Handling Duplicates
8. Time & Space Complexity Analysis
9. Common Use Cases

## API Reference

### BinaryTree Class

| Method | Time | Space | Description |
|--------|------|-------|-------------|
| `__init__(root_val)` | O(1) | O(1) | Create new tree node |
| `insert_left(val)` | O(1) | O(1) | Insert as left child (pushes existing down) |
| `insert_right(val)` | O(1) | O(1) | Insert as right child (pushes existing down) |
| `get_left_child()` | O(1) | O(1) | Get left child node |
| `get_right_child()` | O(1) | O(1) | Get right child node |
| `get_root_val()` | O(1) | O(1) | Get node value |
| `set_root_val(val)` | O(1) | O(1) | Set node value |
| `is_leaf()` | O(1) | O(1) | Check if node is leaf |
| `height()` | O(n) | O(h) | Calculate tree height |
| `size()` | O(n) | O(h) | Count total nodes |

### BinarySearchTree Class

| Method | Avg Time | Worst Time | Space | Description |
|--------|----------|------------|-------|-------------|
| `insert(val)` | O(log n) | O(n) | O(log n) | Insert value maintaining BST property |
| `search(val)` | O(log n) | O(n) | O(log n) | Search for value |
| `delete(val)` | O(log n) | O(n) | O(log n) | Delete value (3 cases handled) |
| `get_min()` | O(log n) | O(n) | O(1) | Find minimum value |
| `get_max()` | O(log n) | O(n) | O(1) | Find maximum value |
| `is_empty()` | O(1) | O(1) | O(1) | Check if tree is empty |
| `size()` | O(n) | O(n) | O(n) | Count total nodes |
| `height()` | O(n) | O(n) | O(n) | Calculate tree height |
| `inorder_traversal()` | O(n) | O(n) | O(n) | Get sorted list of values |
| `is_valid_bst()` | O(n) | O(n) | O(n) | Verify BST property |

**Note**: Worst case O(n) occurs with unbalanced trees (essentially linked lists). Avg case assumes reasonably balanced tree.

### Traversal Functions

| Function | Time | Space | Description |
|----------|------|-------|-------------|
| `preorder(tree, visit)` | O(n) | O(h) | Visit root, left, right |
| `inorder(tree, visit)` | O(n) | O(h) | Visit left, root, right (sorted for BST) |
| `postorder(tree, visit)` | O(n) | O(h) | Visit left, right, root |
| `level_order(tree, visit)` | O(n) | O(w) | Breadth-first (level by level) |
| `*_list(tree)` | O(n) | O(n) | Return traversal as list |
| `tree_to_string(tree)` | O(n) | O(n) | ASCII art visualization |

h = height (recursion stack), w = max width (queue for level-order)

### Binary Search Functions

| Function | Time | Space | Description |
|----------|------|-------|-------------|
| `binary_search(arr, target)` | O(log n) | O(1) | Iterative search |
| `binary_search_recursive(arr, target)` | O(log n) | O(log n) | Recursive search |
| `binary_search_leftmost(arr, target)` | O(log n) | O(1) | Find first occurrence |
| `binary_search_rightmost(arr, target)` | O(log n) | O(1) | Find last occurrence |
| `binary_search_range(arr, target)` | O(log n) | O(1) | Find range (first, last) |
| `binary_search_insert_position(arr, target)` | O(log n) | O(1) | Find insertion index |

All require sorted input arrays.

## Use Cases

### Binary Trees
- Expression trees (math parsing)
- Decision trees (ML, game AI)
- File system hierarchies
- XML/HTML DOM trees

### Binary Search Trees
- Maintaining sorted data
- Database indexing
- Symbol tables (compilers)
- Auto-complete systems

### Traversals
- **Preorder**: Serialization, copying trees
- **Inorder**: Getting sorted BST values
- **Postorder**: Deleting trees, calculating sizes
- **Level-order**: Shortest paths, level processing

### Binary Search
- Dictionary lookups
- Database range queries
- Version control (git bisect)
- Finding insertion positions

## Development

### Running Tests

```bash
# Run all tests
pytest

# With coverage
pytest --cov=tree_examples

# Verbose output
pytest -v
```

### Project Structure

```
tree_examples/
├── src/
│   └── tree_examples/
│       ├── __init__.py              # Package exports
│       ├── binary_tree.py           # BinaryTree implementation
│       ├── binary_search_tree.py    # BST implementation
│       ├── traversals.py            # Traversal algorithms
│       ├── search.py                # Binary search functions
│       └── cli.py                   # Interactive demo
├── tests/
│   └── test_tree_examples.py        # 55 test cases
├── pyproject.toml                   # Package configuration
├── LICENSE                          # MIT License
└── README.md                        # This file
```

## Time Complexity Summary

| Operation | Binary Tree | BST (Balanced) | BST (Worst) | Binary Search |
|-----------|-------------|----------------|-------------|---------------|
| Insert | O(1)* | O(log n) | O(n) | N/A |
| Search | O(n) | O(log n) | O(n) | O(log n) |
| Delete | O(n) | O(log n) | O(n) | N/A |
| Traversal | O(n) | O(n) | O(n) | N/A |
| Min/Max | O(n) | O(log n) | O(n) | O(1)** |

\* For specific position; O(n) to find position  
\** If endpoints known; O(log n) for search

## Requirements

- Python 3.9 or higher
- No external dependencies for core functionality
- pytest for running tests (development)

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Author

**Maxwell Hauser**  
Email: maxwellhauser@gmail.com  
Website: https://www.ambersartisanalknits.com

## Acknowledgments

- Inspired by classic computer science data structures coursework
- Built with educational clarity and production quality in mind
- Part of a comprehensive data structures learning series

## Related Projects

- [heap-examples](https://github.com/mhauserambers/heap-examples) - MinHeap and MaxHeap implementations
- [queue-examples](https://github.com/mhauserambers/queue-examples) - Queue, Deque, and specialized queues
- [stack-examples](https://github.com/mhauserambers/stack-examples) - Stack and utility functions
- [recursion-examples](https://github.com/mhauserambers/recursion-examples) - 40+ recursive algorithms

---

**Happy Tree Traversing! 🌳✨**
