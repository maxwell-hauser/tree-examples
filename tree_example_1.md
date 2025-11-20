# Binary Tree Construction and Traversal

## Question

Consider the following binary tree (rooted at a):

```text
        a
       / \
      b   d
       \    \
        c    e
             /
            f
```

**Part A:** Show the Python statements that would create such a binary tree. Name the reference to the root node `t`.

**Part B:** Show the output of a postorder traversal of the tree.

## Solution

### Part A: Constructing the Tree

Using a `BinaryTree` class with the following methods:

1. `insert_left(value)`
2. `insert_right(value)`
3. `get_left_child()`
4. `get_right_child()`

The tree can be built as follows:

```python
t = BinaryTree('a')
t.insert_left('b')
t.insert_right('d')
t.get_left_child().insert_right('c')
t.get_right_child().insert_right('e')
t.get_right_child().get_right_child().insert_left('f')
```

This produces the exact structure shown above.

### Part B: Postorder Traversal

**Postorder traversal rule:**

1. Traverse the left subtree
2. Traverse the right subtree
3. Visit the root

**Step-by-step traversal:**

1. Start at root `a`
2. Traverse left subtree (`b`)
   - Left child of `b` is None
   - Traverse right child (`c`) → visit `c`
   - Visit `b`
3. Traverse right subtree (`d`)
   - Left child of `d` is None
   - Traverse right child (`e`)
     - Traverse left child (`f`) → visit `f`
     - Right child of `e` is None
     - Visit `e`
   - Visit `d`
4. Finally, visit root `a`

**Collected output (in order):**

```text
c b f e d a
```

## Final Answer

**Part A:** Python statements above construct the tree.

**Part B:** The postorder traversal of the tree is:

```text
c b f e d a
```

## General Pattern (Reusable Insight)

- **Preorder traversal:** Root → Left → Right
- **Inorder traversal:** Left → Root → Right
- **Postorder traversal:** Left → Right → Root

For any binary tree, you can systematically derive the traversal order by applying these rules recursively.

## Additional Traversals

Quick reference for preorder, inorder, and postorder traversals side by side.

### The Tree Structure

```text
        a
       / \
      b   d
       \    \
        c    e
             /
            f
```

### Traversal Results

| Traversal Type | Order of Visit      |
|---------------|---------------------|
| Preorder      | a b c d e f        |
| Inorder       | b c a d f e        |
| Postorder     | c b f e d a        |

### Explanation Highlights

- **Preorder** starts at `a`, then explores left (`b` → `c`), then right (`d` → `e` → `f`).
- **Inorder** goes leftmost first (`b` → `c`), then root `a`, then right subtree (`d` → `f` → `e`).
- **Postorder** finishes each subtree before visiting the root, so the root `a` is last.

This table makes it easy to compare traversal strategies at a glance.

## General Traversal Templates (Pseudocode)

### Preorder Traversal (Root → Left → Right)

```python
def preorder(node):
    if node is not None:
        visit(node)              # Process the root
        preorder(node.left)      # Traverse left subtree
        preorder(node.right)     # Traverse right subtree
```

### Inorder Traversal (Left → Root → Right)

```python
def inorder(node):
    if node is not None:
        inorder(node.left)       # Traverse left subtree
        visit(node)              # Process the root
        inorder(node.right)      # Traverse right subtree
```

### Postorder Traversal (Left → Right → Root)

```python
def postorder(node):
    if node is not None:
        postorder(node.left)     # Traverse left subtree
        postorder(node.right)    # Traverse right subtree
        visit(node)              # Process the root
```

## Quick Reference Table

| Traversal Type | Order of Visit      | Example Use Case                           |
|---------------|---------------------|-------------------------------------------|
| Preorder      | Root → Left → Right | Copying or serializing a tree             |
| Inorder       | Left → Root → Right | Produces sorted order in a BST            |
| Postorder     | Left → Right → Root | Deleting/freeing nodes, evaluating expressions |

## Applied to Tree

For the tree rooted at `a`:

```text
        a
       / \
      b   d
       \    \
        c    e
             /
            f
```

- **Preorder:** a b c d e f
- **Inorder:** b c a d f e
- **Postorder:** c b f e d a
