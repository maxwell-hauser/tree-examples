"""Interactive CLI demonstration of tree data structures.

This module provides an interactive command-line interface for demonstrating
various tree operations, traversals, and search algorithms.
"""

import sys
from typing import Optional
from tree_examples import (
    BinaryTree,
    BinarySearchTree,
    preorder, inorder, postorder, level_order,
    preorder_list, inorder_list, postorder_list, level_order_list,
    tree_to_string,
    binary_search, binary_search_recursive,
    binary_search_leftmost, binary_search_rightmost,
    binary_search_range, binary_search_insert_position
)


def print_header(title: str) -> None:
    """Print a formatted section header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def print_subheader(title: str) -> None:
    """Print a formatted subsection header."""
    print(f"\n--- {title} ---\n")


def demo_binary_tree_basics() -> None:
    """Demonstrate basic binary tree operations."""
    print_header("1. Binary Tree Basics")
    
    print("Creating a binary tree with manual structure:")
    tree = BinaryTree('A')
    tree.insert_left('B')
    tree.insert_right('C')
    tree.get_left_child().insert_left('D')
    tree.get_left_child().insert_right('E')
    tree.get_right_child().insert_left('F')
    tree.get_right_child().insert_right('G')
    
    print(tree_to_string(tree))
    
    print(f"Tree properties:")
    print(f"  - Root value: {tree.get_root_val()}")
    print(f"  - Height: {tree.height()}")
    print(f"  - Size (total nodes): {tree.size()}")
    print(f"  - Is root a leaf? {tree.is_leaf()}")
    print(f"  - Is 'D' a leaf? {tree.get_left_child().get_left_child().is_leaf()}")


def demo_binary_tree_pushdown() -> None:
    """Demonstrate push-down insertion behavior."""
    print_header("2. Binary Tree Push-Down Insertion")
    
    print("Creating simple tree:")
    tree = BinaryTree('A')
    tree.insert_left('B')
    tree.insert_right('C')
    print(tree_to_string(tree))
    
    print("\nInserting 'X' as left child (pushes 'B' down):")
    tree.insert_left('X')
    print(tree_to_string(tree))
    
    print("\nInserting 'Y' as right child (pushes 'C' down):")
    tree.insert_right('Y')
    print(tree_to_string(tree))


def demo_tree_traversals() -> None:
    """Demonstrate different tree traversal methods."""
    print_header("3. Tree Traversal Methods")
    
    print("Building example tree:")
    tree = BinaryTree(1)
    tree.insert_left(2)
    tree.insert_right(3)
    tree.get_left_child().insert_left(4)
    tree.get_left_child().insert_right(5)
    tree.get_right_child().insert_left(6)
    tree.get_right_child().insert_right(7)
    print(tree_to_string(tree))
    
    print_subheader("Preorder (Root → Left → Right)")
    print(f"Traversal: {preorder_list(tree)}")
    print("Use case: Creating a copy of the tree, prefix expressions")
    
    print_subheader("Inorder (Left → Root → Right)")
    print(f"Traversal: {inorder_list(tree)}")
    print("Use case: Getting sorted values from BST")
    
    print_subheader("Postorder (Left → Right → Root)")
    print(f"Traversal: {postorder_list(tree)}")
    print("Use case: Deleting tree, postfix expressions, calculating directory sizes")
    
    print_subheader("Level-Order (Breadth-First)")
    print(f"Traversal: {level_order_list(tree)}")
    print("Use case: Finding shortest path, level-by-level processing")


def demo_bst_basics() -> None:
    """Demonstrate basic BST operations."""
    print_header("4. Binary Search Tree - Insert and Search")
    
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    
    print(f"Inserting values: {values}")
    for val in values:
        bst.insert(val)
    
    print("\nResulting BST structure:")
    if bst.root:
        print(tree_to_string(bst.root))
    
    print(f"\nBST properties:")
    print(f"  - Size: {len(bst)}")
    print(f"  - Height: {bst.height()}")
    print(f"  - Min value: {bst.get_min()}")
    print(f"  - Max value: {bst.get_max()}")
    print(f"  - Is valid BST? {bst.is_valid_bst()}")
    
    print_subheader("Search Operations")
    search_values = [45, 55, 10, 100]
    for val in search_values:
        found = bst.search(val)
        print(f"  Search({val}): {'Found' if found else 'Not found'}")
    
    print_subheader("Inorder Traversal (produces sorted output)")
    print(f"  {bst.inorder_traversal()}")


def demo_bst_delete() -> None:
    """Demonstrate BST deletion with three cases."""
    print_header("5. Binary Search Tree - Delete Operations")
    
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    for val in values:
        bst.insert(val)
    
    print("Initial BST:")
    if bst.root:
        print(tree_to_string(bst.root))
    
    print_subheader("Case 1: Delete Leaf Node (20)")
    bst.delete(20)
    print(f"After deleting 20 (leaf):")
    if bst.root:
        print(tree_to_string(bst.root))
    print(f"Inorder: {bst.inorder_traversal()}")
    
    # Rebuild for next demo
    bst = BinarySearchTree()
    for val in values:
        bst.insert(val)
    
    print_subheader("Case 2: Delete Node with One Child (30)")
    bst.delete(30)
    print(f"After deleting 30 (one child):")
    if bst.root:
        print(tree_to_string(bst.root))
    print(f"Inorder: {bst.inorder_traversal()}")
    
    # Rebuild for next demo
    bst = BinarySearchTree()
    for val in values:
        bst.insert(val)
    
    print_subheader("Case 3: Delete Node with Two Children (70)")
    bst.delete(70)
    print(f"After deleting 70 (two children - replaced with inorder successor 80):")
    if bst.root:
        print(tree_to_string(bst.root))
    print(f"Inorder: {bst.inorder_traversal()}")


def demo_binary_search() -> None:
    """Demonstrate binary search algorithms."""
    print_header("6. Binary Search on Sorted Lists")
    
    arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    print(f"Sorted array: {arr}")
    
    print_subheader("Standard Binary Search")
    search_vals = [7, 14, 1, 19]
    for val in search_vals:
        idx = binary_search(arr, val)
        if idx is not None:
            print(f"  binary_search({val}): Found at index {idx}")
        else:
            print(f"  binary_search({val}): Not found")
    
    print_subheader("Recursive Binary Search")
    for val in [5, 20]:
        idx = binary_search_recursive(arr, val)
        if idx is not None:
            print(f"  binary_search_recursive({val}): Found at index {idx}")
        else:
            print(f"  binary_search_recursive({val}): Not found")


def demo_binary_search_variants() -> None:
    """Demonstrate binary search variants for duplicates."""
    print_header("7. Binary Search - Handling Duplicates")
    
    arr = [1, 2, 2, 2, 2, 3, 4, 5, 5, 5, 6]
    print(f"Array with duplicates: {arr}")
    
    print_subheader("Finding Leftmost and Rightmost Occurrences")
    for target in [2, 5, 1, 6]:
        left = binary_search_leftmost(arr, target)
        right = binary_search_rightmost(arr, target)
        print(f"  Value {target}:")
        print(f"    - Leftmost index: {left}")
        print(f"    - Rightmost index: {right}")
        if left is not None and right is not None:
            print(f"    - Count: {right - left + 1}")
    
    print_subheader("Finding Range of Occurrences")
    for target in [2, 5, 7]:
        range_result = binary_search_range(arr, target)
        print(f"  Range for {target}: {range_result}")
    
    print_subheader("Finding Insertion Position")
    arr2 = [1, 3, 5, 7, 9]
    print(f"Array: {arr2}")
    for target in [0, 4, 6, 10]:
        pos = binary_search_insert_position(arr2, target)
        print(f"  Insert {target} at position {pos} → {arr2[:pos] + [target] + arr2[pos:]}")


def demo_complexity_analysis() -> None:
    """Display complexity analysis for all operations."""
    print_header("8. Time and Space Complexity Analysis")
    
    print_subheader("Binary Tree Operations")
    print("  Operation              Time        Space")
    print("  ─────────────────────  ──────────  ──────────")
    print("  insert_left/right      O(1)        O(1)")
    print("  get_left/right_child   O(1)        O(1)")
    print("  get/set_root_val       O(1)        O(1)")
    print("  is_leaf                O(1)        O(1)")
    print("  height                 O(n)        O(h)*")
    print("  size                   O(n)        O(h)*")
    print("  * h = height (recursion stack)")
    
    print_subheader("Binary Search Tree Operations")
    print("  Operation              Avg Time    Worst Time  Space")
    print("  ─────────────────────  ──────────  ──────────  ──────────")
    print("  insert                 O(log n)    O(n)        O(log n)*")
    print("  search                 O(log n)    O(n)        O(log n)*")
    print("  delete                 O(log n)    O(n)        O(log n)*")
    print("  get_min/get_max        O(log n)    O(n)        O(1)")
    print("  inorder_traversal      O(n)        O(n)        O(n)")
    print("  * Recursion stack space")
    
    print_subheader("Traversal Operations")
    print("  Operation              Time        Space")
    print("  ─────────────────────  ──────────  ──────────")
    print("  preorder               O(n)        O(h)*")
    print("  inorder                O(n)        O(h)*")
    print("  postorder              O(n)        O(h)*")
    print("  level_order            O(n)        O(w)**")
    print("  * h = height (recursion)")
    print("  ** w = max width (queue)")
    
    print_subheader("Binary Search Operations")
    print("  Operation              Time        Space")
    print("  ─────────────────────  ──────────  ──────────")
    print("  binary_search          O(log n)    O(1)")
    print("  binary_search_recur    O(log n)    O(log n)*")
    print("  search_leftmost        O(log n)    O(1)")
    print("  search_rightmost       O(log n)    O(1)")
    print("  search_range           O(log n)    O(1)")
    print("  insert_position        O(log n)    O(1)")
    print("  * Recursion stack")


def demo_use_cases() -> None:
    """Display common use cases for tree structures."""
    print_header("9. Common Use Cases and Applications")
    
    print_subheader("Binary Tree Use Cases")
    print("  • Expression trees (parsing mathematical expressions)")
    print("  • Decision trees (machine learning, game AI)")
    print("  • Huffman coding trees (data compression)")
    print("  • File system hierarchies")
    print("  • Organization charts")
    print("  • XML/HTML DOM trees")
    
    print_subheader("Binary Search Tree Use Cases")
    print("  • Maintaining sorted data with efficient insert/delete")
    print("  • Database indexing")
    print("  • Priority queues (when balanced)")
    print("  • Symbol tables in compilers")
    print("  • Implementing sets and maps")
    print("  • Auto-complete systems")
    
    print_subheader("Traversal Use Cases")
    print("  • Preorder: Tree serialization, creating copies")
    print("  • Inorder: Getting sorted values from BST")
    print("  • Postorder: Deleting trees, calculating directory sizes")
    print("  • Level-order: Finding shortest paths, level-wise processing")
    
    print_subheader("Binary Search Use Cases")
    print("  • Searching in sorted arrays/lists")
    print("  • Finding insertion positions")
    print("  • Range queries in databases")
    print("  • Version control (git bisect)")
    print("  • Spell checkers (dictionary lookups)")
    print("  • Finding square roots (numerical methods)")


def print_menu() -> None:
    """Print the main menu."""
    print("\n" + "=" * 70)
    print("  TREE DATA STRUCTURES - Interactive Demo")
    print("=" * 70)
    print("\n  Choose a demonstration:\n")
    print("    1. Binary Tree Basics")
    print("    2. Binary Tree Push-Down Insertion")
    print("    3. Tree Traversal Methods")
    print("    4. Binary Search Tree - Insert & Search")
    print("    5. Binary Search Tree - Delete Operations")
    print("    6. Binary Search on Sorted Lists")
    print("    7. Binary Search - Handling Duplicates")
    print("    8. Time & Space Complexity Analysis")
    print("    9. Common Use Cases")
    print("    A. Run All Demonstrations")
    print("    Q. Quit")
    print()


def main() -> None:
    """Main entry point for the CLI demo."""
    demos = {
        '1': demo_binary_tree_basics,
        '2': demo_binary_tree_pushdown,
        '3': demo_tree_traversals,
        '4': demo_bst_basics,
        '5': demo_bst_delete,
        '6': demo_binary_search,
        '7': demo_binary_search_variants,
        '8': demo_complexity_analysis,
        '9': demo_use_cases,
    }
    
    if len(sys.argv) > 1:
        # Command-line argument mode
        choice = sys.argv[1].upper()
        if choice == 'A':
            for demo in demos.values():
                demo()
        elif choice in demos:
            demos[choice]()
        elif choice == 'Q':
            return
        else:
            print(f"Invalid option: {choice}")
            print_menu()
        return
    
    # Interactive mode
    while True:
        print_menu()
        choice = input("  Enter your choice: ").strip().upper()
        
        if choice == 'Q':
            print("\nThank you for exploring tree data structures!\n")
            break
        elif choice == 'A':
            for demo in demos.values():
                demo()
                input("\n  Press Enter to continue to next demo...")
        elif choice in demos:
            demos[choice]()
            input("\n  Press Enter to return to menu...")
        else:
            print("\n  Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
